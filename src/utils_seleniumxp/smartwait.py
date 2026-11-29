# Selenium webdriver utilities - XP version
# webdriver class - additional functionalities
# implementation smartwait

"""
module with webdriver class extensions

submodule for smart waiting
"""


# ruff and mypy per file settings
#
# empty lines
# ruff: noqa: E302, E303
# naming conventions
# ruff: noqa: N801, N802, N803, N806, N812, N813, N815, N816, N818, N999
# boolean-type arguments
# ruff: noqa: FBT001, FBT002
# others
# ruff: noqa: B010, E305, E501, ISC002, PLR0914, PLR0917, PLR1702, PLR5501, PLW0717, RUF105, SIM102
#
# disable mypy errors
# mypy: disable-error-code = "no-any-return, attr-defined"

# fmt: off



# TODO Dev:
# - n. a.

# TODO Test:
# - n. a.



from typing import Literal

import utils_seleniumxp

import selenium_autowait
import waitless



# singleton wrapper class for SeleniumXP smart switch
class SmartWaitSwitcherClass:
    """
    SmartWaitSwitcherClass - singleton wrapper class for SeleniumXP smart switch

    switcher class allows to switch between different third party modules to improve waiting and
    to publish interface via a single import
    """

    # singleton constructor
    def __new__(cls):
        """
        __new__ - constructor for GUI wrapper class singleton object
        """

        if not hasattr(cls, '_instance'):
            cls._instance = super().__new__(cls)
        return cls._instance

    def enable_autowait(
        self,
        webdriver: utils_seleniumxp._WebDriver, timeout: float = 0.5
    ) -> utils_seleniumxp._WebDriver:
        """
        enable_autowait - enable 'selenium_autowait'

        disable/enable is run through even if same mode is set to allow to set new parameters for smartwait method

        Args:
            webdriver (utils_seleniumxp._WebDriver): webdriver object
            timeout (float): timeout for selenium_autowait

        Returns:
            utils_seleniumxp._WebDriver: webdriver object
        """

        if getattr(webdriver, "_smartwait_mode", None) is not None:
            self.disable_any(webdriver)
        selenium_autowait.enable_autowait(timeout)
        webdriver._smartwait_mode = "autowait"
        return webdriver

    @staticmethod
    def disable_autowait(webdriver: utils_seleniumxp._WebDriver) -> utils_seleniumxp._WebDriver:
        """
        disable_autowait - disable 'selenium_autowait'

        Args:
            webdriver (utils_seleniumxp._WebDriver): webdriver object

        Returns:
            utils_seleniumxp._WebDriver: webdriver object
        """

        if getattr(webdriver, "_smartwait_mode", None) is not None and webdriver._smartwait_mode == "autowait":
            selenium_autowait.disable_autowait()
            webdriver._smartwait_mode = None
        return webdriver

    def enable_waitless(
        self,
        webdriver: utils_seleniumxp._WebDriver,
        config: waitless.StabilizationConfig | None = None
    ) -> utils_seleniumxp._WebDriver:
        """
        enable_waitless - enable 'selenium_waitless'

        disable/enable is run through even if same mode is set to allow to set new parameters for smartwait method

        Args:
            webdriver (utils_seleniumxp._WebDriver): webdriver object
            config (waitless.StabilizationConfig): config for waitless

        Returns:
            utils_seleniumxp._WebDriver: webdriver object
        """

        if getattr(webdriver, "_smartwait_mode", None) is not None:
            webdriver = self.disable_any(webdriver)
        if config is None:
            config = waitless.StabilizationConfig.relaxed()
        webdriver = waitless.stabilize(webdriver, config)
        webdriver._smartwait_mode = "waitless"
        return webdriver

    @staticmethod
    def disable_waitless(webdriver: utils_seleniumxp._WebDriver) -> utils_seleniumxp._WebDriver:
        """
        disable_waitless - disable 'waitless'

        Args:
            webdriver (utils_seleniumxp._WebDriver): webdriver object

        Returns:
            utils_seleniumxp._WebDriver: webdriver object
        """

        if getattr(webdriver, "_smartwait_mode", None) is not None and webdriver._smartwait_mode == "waitless":
            webdriver = waitless.unstabilize(webdriver)
            webdriver._smartwait_mode = None
        return webdriver

    def enable_smartwait(
        self,
        mode: Literal["autowait", "waitless"],
        webdriver: utils_seleniumxp._WebDriver,
        timeout: float = 0.5,
        config: waitless.StabilizationConfig | None = None
    ) -> utils_seleniumxp._WebDriver:
        """
        enable - enable 3rd party 'smart' waiting routines via mode switch

        Args:
            mode (Literal["autowait", "waitless"]): 3rd party wait module to activate
            webdriver (utils_seleniumxp._WebDriver): webdriver object
            timeout (float): timeout for selenium_autowait
            config (waitless.StabilizationConfig): config for waitless

        Returns:
            utils_seleniumxp._WebDriver: webdriver object
        """

        webdriver = self.disable_any(webdriver)
        if mode == "autowait":
            webdriver = self.enable_autowait(webdriver, timeout)
        elif mode == "waitless":
            if config is None:
                config = waitless.StabilizationConfig.relaxed()
            webdriver = self.enable_waitless(webdriver, config)
        else:
            err_msg = "Invalid smartwait mode."
            raise utils_seleniumxp.ErrorUtilsSelenium(err_msg)
        return webdriver

    def disable_any(self, webdriver: utils_seleniumxp._WebDriver) -> utils_seleniumxp._WebDriver:
        """
        disable_any - disable all 3rd party 'smart' waiting routines

        Args:
            webdriver (utils_seleniumxp._WebDriver): webdriver object

        Returns:
            utils_seleniumxp._WebDriver: webdriver object
        """

        if getattr(webdriver, "_smartwait_mode", None) is not None:
            if webdriver._smartwait_mode == "autowait":
                webdriver = self.disable_autowait(webdriver)
            elif webdriver._smartwait_mode == "waitless":
                webdriver = self.disable_waitless(webdriver)
            else:
                err_msg = "Invalid smartwait mode."
                raise utils_seleniumxp.ErrorUtilsSelenium(err_msg)
        return webdriver


# initialize SmartSwitcher
SmartWaitSwitcher = SmartWaitSwitcherClass()


# module level caller stubs for SmartWaitSwitcherClass singleton object

def enable_autowait(
    webdriver: utils_seleniumxp._WebDriver,
    timeout: float = 0.5
) -> utils_seleniumxp._WebDriver:
    """
    enable_autowait - enable 'selenium_autowait'

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object
        timeout (float): timeout for selenium_autowart

    Returns:
        utils_seleniumxp._WebDriver: webdriver object
    """
    return SmartWaitSwitcher.enable_autowait(webdriver, timeout)

def disable_autowait(webdriver: utils_seleniumxp._WebDriver) -> utils_seleniumxp._WebDriver:
    """
    disable_autowait - disable 'selenium_autowait'

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object

    Returns:
        utils_seleniumxp._WebDriver: webdriver object
    """
    return SmartWaitSwitcher.disable_autowait(webdriver)

def enable_waitless(
    webdriver: utils_seleniumxp._WebDriver,
    config: waitless.StabilizationConfig | None = None
) -> utils_seleniumxp._WebDriver:
    """
    enable_waitless - enable 'selenium_waitless'

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object
        config (waitless.StabilizationConfig): config for waitless

    Returns:
        utils_seleniumxp._WebDriver: webdriver object
    """
    return SmartWaitSwitcher.enable_waitless(webdriver, config)

def disable_waitless(webdriver: utils_seleniumxp._WebDriver) -> utils_seleniumxp._WebDriver:
    """
    disable_waitless - disable 'waitless'

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object

    Returns:
        utils_seleniumxp._WebDriver: webdriver object
    """
    return SmartWaitSwitcher.disable_waitless(webdriver)

def enable_smartwait(
    mode: Literal["autowait", "waitless"],
    webdriver: utils_seleniumxp._WebDriver,
    timeout: float = 0.5,
    config: waitless.StabilizationConfig | None = None
) -> utils_seleniumxp._WebDriver:
    """
    enable - enable 3rd party 'smart' waiting routines via mode switch

    Args:
        mode (Literal["autowait", "waitless"]): 3rd party wait module to activate
        webdriver (utils_seleniumxp._WebDriver): webdriver object
        timeout (float): timeout for selenium_autowait
        config (waitless.StabilizationConfig): config for waitless

    Returns:
        utils_seleniumxp._WebDriver: webdriver object
    """
    return SmartWaitSwitcher.enable_smartwait(mode, webdriver, timeout, config)

def disable_any(webdriver: utils_seleniumxp._WebDriver) -> utils_seleniumxp._WebDriver:
    """
    disable_any - disable all 3rd party 'smart' waiting routines

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object

    Returns:
        utils_seleniumxp._WebDriver: webdriver object
    """
    return SmartWaitSwitcher.disable_any(webdriver)
