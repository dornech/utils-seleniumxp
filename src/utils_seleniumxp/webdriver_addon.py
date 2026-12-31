# Selenium webdriver utilities - XP version
# webdriver class - additional functionalities
# implementation via mixin class or monkey-patching alternatively

"""
module with webdriver class extensions

Webdriver extensions include:
- speed-up for finding elements using parsel
- access to shadow DOM (with translation of xpath to css)
- helper closing pop-ups
- wait functions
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
# ruff: noqa: B010, E301, E305, E501, F403, F405, PLR0904, PLR0914, PLR0917, PLR1702, PLR5501, PLW0717, RUF075, RUF105, S101, SIM102, TID252
#
# disable mypy errors
# mypy: disable-error-code = "no-any-return, attr-defined, union-attr, unused-ignore"

# fmt: off



# TODO Dev:
# - find_element_frames -> loop across frames automatically?
# - integrate new Selenium 4.x API functions
#   - scroll from Actions-API (instead of script calling)
#     see https://www.selenium.dev/documentation/webdriver/actions_api/wheel/

# TODO Test:
# - n. a.



from typing import cast, TypeVar
# from collections.abc import Callable, Generator
from collections.abc import Generator

import contextlib

# import time
import fnmatch  # alternative: simplematch

# import collections

# import cssify
from seleniumrequests.request import RequestsSessionMixin as _RequestsSessionMixin

import utils_seleniumxp

from .webdriver_addons.close_popups import *
from .webdriver_addons.shadow_dom import *
from .webdriver_addons.windowopen_logger import *



# block direct calling
# __all__ = []



# unwrap webdriver - used f. e. in conjunctionw ith waitless
def _unwrap_webdriver(webdriver: utils_seleniumxp._WebDriver) -> utils_seleniumxp._WebDriver:
    return getattr(webdriver, "_driver", webdriver)


# webdriver mixins approach - require Mixin classes to be used for additional functionality
# mixin-class required per browser specific webdriver class
# optional: monkey-patching by setattr (assumption: derived wrapper classes should automatically inherit methods)

# mixin object for normal webdriver
class _WebDriverMixin:
    """
    _WebDriverMixin - mixin class with extensions
    """

    # call __init__ of base class to avoid it is ignored due to mixin MRO
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    # mixin for check on Chromium browser and CDP support

    def is_chromium(self) -> bool:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return is_chromium(self)

    def is_chromium_browser(self) -> bool:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return is_chromium(self)

    def supports_cdp(self) -> bool:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return supports_cdp(self)

    # mixin for get_user_agent
    def get_user_agent(self) -> str:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return get_user_agent(self)

    # mixin for is_present / is_element_present

    def is_present(self, by: utils_seleniumxp.By, value: str, use_parsel: bool = True) -> bool:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return is_present(self, by, value, use_parsel)

    def is_element_present(self, by: utils_seleniumxp.By, value: str, use_parsel: bool = True) -> bool:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return is_present(self, by, value, use_parsel)

    # mixin for find_elements_optimized
    def find_elements_optimized(
        self, by: utils_seleniumxp.By, value: str, use_parsel: bool = True
    ) -> list[utils_seleniumxp._WebElement]:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return find_elements_optimized(self, by, value, use_parsel)

    # mixin for find_shadowroot, find_elements_shadowdom and find_element_shadowdom

    def find_root_shadowdom_simple(self, by: utils_seleniumxp.By, value: str) ->  utils_seleniumxp._ShadowRoot | None:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return find_root_shadowdom_simple(self, by, value)

    def find_root_shadowdom(self, locator_list: utils_seleniumxp.SeleniumLocator | list[utils_seleniumxp.SeleniumLocator]) ->  utils_seleniumxp._ShadowRoot | None:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return find_root_shadowdom(self, locator_list)

    def find_elements_shadowdom_simple(
        self, by: utils_seleniumxp.By, value: str, shadowroot: utils_seleniumxp._ShadowRoot | utils_seleniumxp._WebElement
    ) -> list[utils_seleniumxp._WebElement] | None:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return find_elements_shadowdom_simple(self, by, value, shadowroot)

    def find_elements_shadowdom(
        self,
        locator_list: utils_seleniumxp.SeleniumLocator | list[utils_seleniumxp.SeleniumLocator],
        js_condition: str | None = None,
        shadowroot: utils_seleniumxp._ShadowRoot | utils_seleniumxp._WebElement | None = None
    ) -> list[utils_seleniumxp._WebElement] | None:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return find_elements_shadowdom(self, locator_list, js_condition, shadowroot)

    def find_element_shadowdom_simple(
        self, by: utils_seleniumxp.By, value: str, shadowroot: utils_seleniumxp._ShadowRoot | utils_seleniumxp._WebElement
    ) -> utils_seleniumxp._WebElement | None:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return find_element_shadowdom_simple(self, by, value, shadowroot)

    def find_element_shadowdom(
        self,
        locator_list: utils_seleniumxp.SeleniumLocator | list[utils_seleniumxp.SeleniumLocator],
        js_condition: str | None = None,
        shadowroot: utils_seleniumxp._ShadowRoot | utils_seleniumxp._WebElement | None = None,
        raise_not_found: bool = False,
        raise_not_unique: bool = False
    ) -> utils_seleniumxp._WebElement | None:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return find_element_shadowdom(self, locator_list, js_condition, shadowroot, raise_not_found, raise_not_unique)

    # mixin for is_present_shadowdom / is_element_present_shadowdom

    def is_present_shadowdom(
        self,
        locator_list: utils_seleniumxp.SeleniumLocator | list[utils_seleniumxp.SeleniumLocator],
        js_condition: str | None = None,
        shadowroot: utils_seleniumxp._ShadowRoot | utils_seleniumxp._WebElement | None = None
    ) -> bool:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return is_present_shadowdom(self, locator_list, js_condition, shadowroot)

    def is_element_present_shadowdom(
        self,
        locator_list: utils_seleniumxp.SeleniumLocator | list[utils_seleniumxp.SeleniumLocator],
        js_condition: str | None = None,
        shadowroot: utils_seleniumxp._ShadowRoot | utils_seleniumxp._WebElement | None = None
    ) -> bool:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return is_present_shadowdom(self, locator_list, js_condition, shadowroot)

    # mixin for hover over element
    def hover_over_element(
        self, by: utils_seleniumxp.By, value: str, by_host: utils_seleniumxp.By | None = None, value_host: str | None = None
    ) -> None:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        hover_over_element(self, by, value, by_host, value_host)

    # mixin for handle_alert
    def handle_alert(self, alerttext: str, accept: bool = False) -> bool:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return handle_alert(self, alerttext, accept)

    # mixin for closepopup routines

    def closepopup(
        self,
        locator_click: utils_seleniumxp.SeleniumLocator,
        wait_click: float,
        check_click: bool = False,
        locator_iframe: utils_seleniumxp.SeleniumLocator | None = None,
        wait_iframe: float = 1,
        locator_shadowdomhost: utils_seleniumxp.SeleniumLocator | list[utils_seleniumxp.SeleniumLocator] | None = None
    ) -> bool:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return closepopup(self, locator_click, wait_click, check_click, locator_iframe, wait_iframe, locator_shadowdomhost)

    def closepopup_queueadd(
        self,
        locator_click: utils_seleniumxp.SeleniumLocator,
        wait_click: float,
        check_click: bool = False,
        locator_iframe: utils_seleniumxp.SeleniumLocator | None = None,
        wait_iframe: float = 1,
        locator_shadowdomhost: utils_seleniumxp.SeleniumLocator | list[utils_seleniumxp.SeleniumLocator] | None = None
    ) -> None:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        closepopup_queueadd(self, locator_click, wait_click, check_click, locator_iframe, wait_iframe, locator_shadowdomhost)

    def closepopup_queueprocessing(self, firstonly: bool = True) -> bool:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return closepopup_queueprocessing(self, firstonly)

    # mixin for closewindows
    def closewindows(self, keepwindows: list) -> None:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        closewindows(self, keepwindows)

    def close_windows(self, keepwindows: list) -> None:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        closewindows(self, keepwindows)

    # mixin for window.open logger

    def window_open_logger(self) -> None:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return window_open_logger(self)

    def enable_wol(self) -> bool:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return enable_wol(self)

    def disable_wol(self) -> bool:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return disable_wol(self)

    def clear_wol(self) -> bool:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return clear_wol(self)

    def last_logentry_wol(self) -> dict:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return last_logentry_wol(self)

    def log_wol(self) -> list[dict]:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return log_wol(self)

    def status_wol(self) -> dict:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return status_wol(self)

    # mixin for wait4AJAX, wait4HTMLstable and wait for DOM via DOM observer

    def wait_for_AJAX(self, timeout: int = 15, min_wait: float = 0.0) -> bool:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return wait_for_AJAX(self, timeout, min_wait)

    def wait4AJAX(self, timeout: int = 15, min_wait: float = 0.0) -> bool:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return wait_for_AJAX(self, timeout, min_wait)

    def wait_for_html_stable(self, wait: float = 0.1, max_wait: float = 0.5) -> bool:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return wait_for_html_stable(self, wait, max_wait)

    def wait4HTMLstable(self, wait: float = 0.1, max_wait: float = 0.5) -> bool:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return wait_for_html_stable(self, wait, max_wait)

    def register_dom_observer(self) -> str:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return register_dom_observer(self)

    def unregister_dom_observer(self, observer_id: str | None = None):
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return unregister_dom_observer(self, observer_id)

    def install_dom_observer(self):
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return install_dom_observer(self)

    def uninstall_dom_observer(self):
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return uninstall_dom_observer(self)

    def check_dom_observer(self) -> bool:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return check_dom_observer(self)

    def get_dom_observer_status(self) -> dict | None:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return get_dom_observer_status(self)

    def set_dom_observer_logging(self, enabled: bool = True) -> None:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return set_dom_observer_logging(self)

    def wait_for_dom_quiet(self, quiet_ms: int = 500, timeout: float = 15):
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return wait_for_dom_quiet(self, quiet_ms, timeout)

    def wait4DOMquiet(self, quiet_ms: int = 500, timeout: float = 15):
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return wait_for_dom_quiet(self, quiet_ms, timeout)

    # extended wait for page load - source from ObeytheTestingGoat
    def wait_for_page_load(self, timeout=10) -> contextlib.AbstractContextManager:
        assert isinstance(self, utils_seleniumxp._WebDriver)
        return wait_for_page_load(self, timeout)


# TypeVar for custom classes to help MyPy
T = TypeVar("T", bound="utils_seleniumxp._WebDriver")

# mixin overlay for 3rd party extensions always mixed in
def WebDriverMixedinOnly3rdParty(cls_webdriver: type[T]) -> type[T]:
    """
    WebDriverMixedinOnly3rdParty - factory function for custom class with fixed 3rd party mixins

    The factory function mechanism is required to use alternative base classes like
    undetected_chromedriver.

    Args:
        cls_webdriver (type[utils_seleniumxp._WebDriver]): base class

    Returns:
        type[utils_seleniumxp._WebDriver]: custom webdriver class with mixin
    """

    class WebDriverClassCustom(_RequestsSessionMixin, cls_webdriver):  # type: ignore[valid-type, misc]
        pass

    return cast(type[T], WebDriverClassCustom)

# own mixin overlay
def WebDriverMixedin(cls_webdriver: type[T]) -> type[T]:
    """
    WebDriverMixedin - factory function for custom class with fixed 3rd party mixins and own mixin

    The factory function mechanism is required to use alternative base classes like
    undetected_chromedriver.

    Args:
        cls_webdriver (type[utils_seleniumxp._WebDriver]): base class

    Returns:
        type[utils_seleniumxp._WebDriver]: custom webdriver class with mixin
    """

    class WebDriverClassCustom(_WebDriverMixin, _RequestsSessionMixin, cls_webdriver):  # type: ignore[valid-type, misc]
        pass

    return cast(type[T], WebDriverClassCustom)

# mixin class for eventfiring webdriver
class EventFiringWebDriverExtendedMixedin(utils_seleniumxp.eventfiring_addon.EventFiringWebDriverExtended):  # docsig: disable
    """
    EventFiringWebDriverExtendedMixedin - mixin class for eventfiring webdriver
    """

    # mixin for closepopup routines

    def closepopup(
        self,
        locator_click: utils_seleniumxp.SeleniumLocator,
        wait_click: float,
        check_click: bool = False,
        locator_iframe: utils_seleniumxp.SeleniumLocator | None = None,
        wait_iframe: float = 1,
        locator_shadowdomhost: utils_seleniumxp.SeleniumLocator | list[utils_seleniumxp.SeleniumLocator] | None = None
    ) -> bool:
        return closepopup_eventfiring(self, locator_click, wait_click, check_click, locator_iframe, wait_iframe, locator_shadowdomhost)

    def closepopup_queueadd(
        self, locator_click:
        utils_seleniumxp.SeleniumLocator,
        wait_click: float,
        check_click: bool = False,
        locator_iframe: utils_seleniumxp.SeleniumLocator | None = None,
        wait_iframe: float = 1,
        locator_shadowdomhost: utils_seleniumxp.SeleniumLocator | list[utils_seleniumxp.SeleniumLocator] | None = None
    ) -> bool:
        return closepopup_queueadd_eventfiring(self, locator_click, wait_click, check_click, locator_iframe, wait_iframe, locator_shadowdomhost)

    def closepopup_queueprocessing(self, firstonly: bool = True) -> bool:
        return closepopup_queueprocessing_eventfiring(self, firstonly)


# check Chromium browser and CDP support

def is_chromium(webdriver: utils_seleniumxp._WebDriver) -> bool:
    """
    is_chromium - check whether the browser is Chromium-based.

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object

    Returns:
        bool: Chromium flag
    """

    browser_name = webdriver.capabilities.get("browserName", "").lower()
    return browser_name in {"chrome", "msedge", "opera", "brave", "vivaldi"}

def is_chromium_browser(webdriver: utils_seleniumxp._WebDriver) -> bool:
    """
    is_chromium_browser - check whether the browser is Chromium-based.

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object

    Returns:
        bool: Chromium flag
    """
    return is_chromium(webdriver)

def supports_cdp(webdriver: utils_seleniumxp._WebDriver) -> bool:
    """
    supports CDP - check if brwoser supports CDP

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object

    Returns:
        boll: CDP support flag
    """

    try:
        webdriver.execute_cdp_cmd("Browser.getVersion", {})
        return True
    except Exception:
        return False

# direct settattr instead of mixin-object but avoid name conflict
# (not relevant for EventFiringWebDriver)
if not utils_seleniumxp.mixinactive:
    setattr(utils_seleniumxp._WebDriver, "is_chromium", is_chromium)
    setattr(utils_seleniumxp._WebDriver, "is_chromium_browser", is_chromium)
    setattr(utils_seleniumxp._WebDriver, "supports_cdp", supports_cdp)


# user agent

# get user agent via JavaScript
def get_user_agent(webdriver: utils_seleniumxp._WebDriver) -> str:
    """
    get_user_agent - get user agent via javascript

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object

    Returns:
        str: user agent string
    """
    return webdriver.execute_script("return navigator.userAgent")

# direct settattr instead of mixin-object but avoid name conflict
if not utils_seleniumxp.mixinactive:
    setattr(utils_seleniumxp._WebDriver, "get_user_agent", get_user_agent)


# element present

# check if element is present
def is_present(
    webdriver: utils_seleniumxp._WebDriver,
    by: utils_seleniumxp.By,
    value: str,
    use_parsel: bool = True
) -> bool:
    """
    is_present - check if webelement is present

    If element is not present, the standard routine is pretty time-consuming compared to parsel
    using C implemented lxml library. The overhead caused by the library is comparably slow.
    However, parsel can only be used for XPATH and CSS.

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object
        by (utils_seleniumxp.By): locator type
        value (str): locator value
        use_parsel (bool, optional): flag to use parsel. Defaults to True.

    Returns:
        bool: flag if element is present or not
    """

    if use_parsel and by in {utils_seleniumxp.By.XPATH, utils_seleniumxp.By.CSS_SELECTOR}:
        parsedhtml = utils_seleniumxp.locatorutils.parselSelectorExtension(text=webdriver.page_source)
        return len(parsedhtml.css_or_xpath(utils_seleniumxp.SeleniumLocator(by, value)).getall()) > 0
    else:
        # alternative variant -> as slow as try-variant if not present (even slightly slower in case element is present)
        # but potentially more errors if descriptor is not unique
        # return len(webdriver.find_elements(by, value)) > 0
        try:
            webdriver.find_element(by, value)
        except Exception:
            return False
        else:
            return True

def is_element_present(
    webdriver: utils_seleniumxp._WebDriver,
    by: utils_seleniumxp.By,
    value: str,
    use_parsel: bool = True
) -> bool:
    """
    is_element_present - check if webelement is present (alternative caller vor _is_present)
    """
    return is_present(webdriver, by, value, use_parsel)

# direct settattr instead of mixin-object but avoid name conflict
# (not relevant for EventFiringWebDriver)
if not utils_seleniumxp.mixinactive:
    setattr(utils_seleniumxp._WebDriver, "is_present", is_present)
    setattr(utils_seleniumxp._WebDriver, "is_element_present", is_present)


# find elements - optimized if not present

# find elements optimized
def find_elements_optimized(
    webdriver: utils_seleniumxp._WebDriver,
    by: utils_seleniumxp.By,
    value: str,
    use_parsel: bool = True
) -> list[utils_seleniumxp._WebElement]:
    """
    find_elements_optimized - optimized find_elements using parsel

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object
        by (utils_seleniumxp.By): locator type
        value (str): locator value
        use_parsel (bool, optional): flag to use parsel. Defaults to True.

    Returns:
        list[utils_seleniumxp._WebElement]: list of webelements matching locator
    """

    if use_parsel and by in {utils_seleniumxp.By.XPATH, utils_seleniumxp.By.CSS_SELECTOR}:
        if webdriver.is_present(by, value, use_parsel):
            return webdriver.find_elements(by, value)
        else:
            return []
    else:
        return webdriver.find_elements(by, value)

# direct settattr instead of mixin-object but avoid name conflict
# (not relevant for EventFiringWebDriver)
if not utils_seleniumxp.mixinactive:
    setattr(utils_seleniumxp._WebDriver, "find_elements_optimized", find_elements_optimized)


# hover over element

# hover over element
def hover_over_element(
    webdriver: utils_seleniumxp._WebDriver,
    by: utils_seleniumxp.By,
    value: str,
    by_host: utils_seleniumxp.By | None = None,
    value_host: str | None = None
) -> None:
    """
    hover_over_element - action chain to hover over element

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object
        by (utils_seleniumxp.By): locator type
        value (str): locator value
        by_host (utils_seleniumxp.By, optional): locator type of shadowhost. Defaults to None.
        value_host (str, optional): locator value of shadowhost. Defaults to None.
"""

    if value_host is None:
        if webdriver.is_present(by, value):
            webelement = webdriver.find_element(by, value)
    else:
        shadowroot = webdriver.find_root_shadowdom_simple(by_host, value_host)
        webelement = webdriver.find_element_shadowdom_simple(by, value, shadowroot)
    utils_seleniumxp.ActionChains(webdriver).move_to_element(webelement).perform()

# direct settattr instead of mixin-object but avoid name conflict
# (not relevant for EventFiringWebDriver)
if not utils_seleniumxp.mixinactive:
    setattr(utils_seleniumxp._WebDriver, "hover_over_element", hover_over_element)


# alert handling

# alert handler including check of alert text
def handle_alert(webdriver: utils_seleniumxp._WebDriver, alerttext: str, accept: bool = False) -> bool:
    """
    handle_alert - handle alert

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object
        alerttext (str): alert text
        accept (bool, optional): accept yes or no. Defaults to False.

    Returns:
        bool: flag if alert was processed successfully or not
    """

    if utils_seleniumxp.ExpectedConditions.alert_is_present():  # type: ignore[truthy-function]
        try:
            alert = webdriver._switch_to.alert
            alertmatch = (not alerttext or fnmatch.fnmatch(alert.text, "*" + alerttext + "*"))
            if alertmatch:
                if accept:
                    alert.accept()
                else:
                    alert.dismiss()
                return True
            else:
                return False
        except utils_seleniumxp.WebDriverExceptions.NoAlertPresentException:
            return False
    else:
        return False

# direct settattr instead of mixin-object but avoid name conflict
if not utils_seleniumxp.mixinactive:
    setattr(utils_seleniumxp._WebDriver, "handle_alert", handle_alert)
    setattr(utils_seleniumxp.eventfiring_addon.EventFiringWebDriverExtended, "handle_alert", handle_alert)


# close new windows opened automatically f. e. by downloads

# close new windows opened by automatic downloads, ...
# note: transfer value for parameter keepwindows as list even if a single handle !!!
def closewindows(webdriver: utils_seleniumxp._WebDriver, keepwindows: list) -> None:
    """
    closewindows - close windows except those in 'keeplist'

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object
        keepwindows (list): list with windows to keep
    """

    keepcount: int = len(keepwindows)
    if keepcount == 0:
        return

    while len(webdriver.window_handles) > keepcount:
        for handle in reversed(webdriver.window_handles):
            if handle not in keepwindows:
                webdriver.switch_to.window(handle)
                webdriver.close()
                break

def close_windows(webdriver: utils_seleniumxp._WebDriver, keepwindows: list) -> None:
    """
    close_windows - close windows except those in 'keeplist'

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object
        keepwindows (list): list with windows to keep
    """

    closewindows(webdriver, keepwindows)

# direct settattr instead of mixin-object but avoid name conflict
if not utils_seleniumxp.mixinactive:
    setattr(utils_seleniumxp._WebDriver, "closewindows", closewindows)
    setattr(utils_seleniumxp._WebDriver, "close_windows", closewindows)


# extended waits

# wait for AJAX script and readyState
# first check if jQuery is active

def wait_for_AJAX(webdriver: utils_seleniumxp._WebDriver, timeout: int = 10, min_wait: float = 0.5) -> bool:
    """
    wait_for_AJAX - wait routine checking jQuery.active via JavaScript and document.readyState

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object
        timeout (int): timeout
        min_wait (float, optional): minimum wait time. Defaults to 0.5.

    Returns:
        bool: flag if timeout reached
    """

    # check "smartwait" mode not used
    if getattr(webdriver, "_smartwait_mode", None) is not None:
        # check jQuery state
        starttime = time.time()
        timeoutscript = False
        try:
            utils_seleniumxp.WebDriverWait(webdriver, 1).until(lambda webdriver: webdriver.execute_script('return jQuery.active') == 0)
        except (utils_seleniumxp.WebDriverExceptions.JavascriptException, utils_seleniumxp.WebDriverExceptions.TimeoutException):
            pass
        else:
            try:
                utils_seleniumxp.WebDriverWait(webdriver, timeout).until(lambda webdriver: webdriver.execute_script('return jQuery.active') == 0)
            except utils_seleniumxp.WebDriverExceptions.TimeoutException:
                timeoutscript = True
        # check document.readyState
        timeoutdocrs = False
        try:
            utils_seleniumxp.WebDriverWait(webdriver, timeout).until(lambda webdriver: webdriver.execute_script('return document.readyState') == 'complete')
        except utils_seleniumxp.WebDriverExceptions.TimeoutException:
            timeoutdocrs = True
        while (time.time() < starttime + min_wait):
            time.sleep(0.1)
        return timeoutscript or timeoutdocrs
    else:
        return False

def wait4AJAX(webdriver: utils_seleniumxp._WebDriver, timeout: int = 10, min_wait: float = 0.5) -> bool:
    """
    wait4AJAX - wait routine checking jQuery.active via JavaScript and document.readyState

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object
        timeout (int): timeout
        min_wait (float, optional): minimum wait time. Defaults to 0.5.

    Returns:
        bool: flag if timeout reached
    """
    return wait_for_AJAX(webdriver, timeout, min_wait)

# wait for HTML, AJAX script and readyState

def wait_for_html_stable(webdriver: utils_seleniumxp._WebDriver, wait: float = 0.1, max_wait: float = 0.5) -> bool:
    """
    wait_for_HTML_stable - wait routine checking stability page source

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object
        wait (float, optional): wait between re-checks. Defaults to 0.1.
        max_wait (float, optional): timeout. Defaults to 0.5.

    Returns:
        bool: flag if page source is stable
    """

    # check "smartwait" mode not used
    if getattr(webdriver, "_smartwait_mode", None) is not None:
        # call "lower" level wait
        wait4AJAX(webdriver)
        HTMLprev = ""
        starttime = time.time()
        # check for HTML source stable
        while (HTMLprev != webdriver.page_source and (time.time() < starttime + max_wait)):
            HTMLprev = webdriver.page_source
            time.sleep(wait)
        return HTMLprev == webdriver.page_source
    else:
        return True

def wait4HTMLstable(webdriver: utils_seleniumxp._WebDriver, wait: float = 0.1, max_wait: float = 0.5) -> bool:
    """
    wait4HTMLstable - wait routine checking stability page source

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object
        wait (float, optional): wait between re-checks. Defaults to 0.1.
        max_wait (float, optional): timeout. Defaults to 0.5.

    Returns:
        bool: flag if page source is stable
    """
    return wait_for_html_stable(webdriver, wait, max_wait)

# wait using a DOM observer injected via JavaScript

# wait for DOM quiet - DOM observer skript
script_dom_observer = """
    (() => {
        // Prevent double installation
        if (window.__domObserver) {
            if (!window.__domActivity) {
                window.__domActivity = {
                    lastMutation: Date.now(),
                    count: 0,
                    installed: true,
                    logging: false
                };
            }
            return;
        }

        window.__domActivity = {
            lastMutation: Date.now(),
            count: 0,
            logging: false
        };

        const describeNode = (node) => {
            if (node.nodeType !== Node.ELEMENT_NODE) {
                return node.nodeName;
            }
            let description = node.tagName.toLowerCase();
            if (node.id) {
                description += "#" + node.id;
            }
            if (node.classList.length) {
                description += "." + [...node.classList].join(".");
            }
            return description;
        };

        window.__domObserver = new MutationObserver((mutations) => {
            window.__domActivity.lastMutation = Date.now();
            window.__domActivity.count += mutations.length;

            if (!window.__domActivity.logging) {
                return;
            }

            mutations.forEach((mutation) => {
                const info = {
                    type: mutation.type,
                    target: describeNode(mutation.target)
                };
                if (mutation.type === "attributes") {
                    info.attribute = mutation.attributeName;
                    info.oldValue = mutation.oldValue;
                    info.newValue = mutation.target.getAttribute(
                        mutation.attributeName
                    );
                }
                if (mutation.type === "childList") {
                    info.added = [...mutation.addedNodes].map(describeNode);
                    info.removed = [...mutation.removedNodes].map(describeNode);
                }
                if (mutation.type === "characterData") {
                    info.oldValue = mutation.oldValue;
                    info.newValue = mutation.target.textContent;
                }
                console.debug("[DOM Observer]", info);
            });
        });

        // Observe the complete document
        window.__domObserver.observe(document, {
            childList: true,
            subtree: true,
            attributes: true,
            attributeOldValue: true,
            characterData: true,
            characterDataOldValue: true
        });

        console.info("[DOM Observer] installed");
    })();
"""

# wait for DOM quiet - register DOM observer in CDP
def register_dom_observer(webdriver: utils_seleniumxp._WebDriver) -> str:
    """
    register_dom_observer - inject javascript for DOM observer with every new document / page load

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object

    Returns:
        str: registration ID in CDP for DOM observer
    """

    observer_id = getattr(webdriver, "_dom_observer_id", None)
    if observer_id:
        # ensure DOM observer is also installed in current document
        install_dom_observer(webdriver)
        return observer_id

    webdriver_unwrapped_ensured = _unwrap_webdriver(webdriver)
    try:
        result = webdriver.execute_cdp_cmd(
            "Page.addScriptToEvaluateOnNewDocument",
            {"source": script_dom_observer}
        )
        observer_id = result["identifier"]
        # save ID immediately to allow rollback
        webdriver_unwrapped_ensured._dom_observer_id = observer_id
        # also install in the current document
        webdriver.execute_script(script_dom_observer)
    except Exception as exc:
        if observer_id:
            with contextlib.suppress(Exception):
                webdriver.execute_cdp_cmd("Page.removeScriptToEvaluateOnNewDocument", {"identifier": observer_id})
            webdriver_unwrapped_ensured._dom_observer_id = None
        err_msg = "DOM observer registration requires CDP support."
        raise RuntimeError(err_msg) from exc

    return webdriver_unwrapped_ensured._dom_observer_id

# wait for DOM quiet - unregister DOM observer
def unregister_dom_observer(webdriver: utils_seleniumxp._WebDriver, observer_id: str | None = None) -> None:
    """
    unregister_dom_observer - unregister javascript for installation of DOM observer with every new document / page load

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object
        observer_id(Optional str): observer id
    """

    webdriver_unwrapped_ensured = getattr(webdriver, "_driver", webdriver)

    observer_id = observer_id or getattr(webdriver_unwrapped_ensured, "_dom_observer_id", None)
    if not observer_id:
        return

    try:
        webdriver.execute_cdp_cmd("Page.removeScriptToEvaluateOnNewDocument", {"identifier": observer_id})
    except Exception as exc:
        err_msg = "DOM observer unregistration requires CDP support."
        raise RuntimeError(err_msg) from exc

    webdriver_unwrapped_ensured._dom_observer_id = None

# wait for DOM quiet - install DOM observer in current document
def install_dom_observer(webdriver: utils_seleniumxp._WebDriver) -> None:
    """
    install_dom_observer - inject javascript for DOM observer in current document
    Note: is destroyed after every new page load

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object
    """

    webdriver.execute_script(script_dom_observer)

# wait for DOM quiet - uninstall DOM observer
def uninstall_dom_observer(webdriver: utils_seleniumxp._WebDriver) -> None:
    """
    uninstall_dom_observer - uninstall DOM observer

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object
    """
    if check_dom_observer(webdriver):
        webdriver.execute_script("""
            if (window.__domObserver) {
                window.__domObserver.disconnect();
                window.__domObserver = null;
            }

            if (window.__domActivity) {
                window.__domActivity.installed = false;
            }
    """)

# wait for DOM quiet - check DOM observer
def check_dom_observer(webdriver: utils_seleniumxp._WebDriver) -> bool:
    """
    check_dom_observer - check DOM observer if installed

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object

    Returns:
        bool: check flag if DOM observer installed
    """
    status = get_dom_observer_status(webdriver)
    if status is not None:
        return status["observer_exists"] and status["activity_exists"] and status["installed"]
    else:
        return False

# wait for DOM quiet - get DOM observer status
def get_dom_observer_status(webdriver: utils_seleniumxp._WebDriver) -> dict | None:
    """
    get_dom_observer_status - get DOM observer statistics as help for debugging

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object

    Returns:
        dict | None : status of DOM observer if installed else None
    """

    if check_dom_observer(webdriver):
        return webdriver.execute_script("""
            return {
                installed: window.__domActivity?.installed ?? false,
                observer_exists: !!window.__domObserver,
                activity_exists: !!window.__domActivity,
                logging: window.__domActivity?.logging ?? false,
                lastMutation: window.__domActivity?.lastMutation ?? null,
                count: window.__domActivity?.count ?? 0,
                url: location.href,
                readyState: document.readyState
            };
        """)
    else:
        return None

# wait for DOM quiet - switch DOM observer console logging
def set_dom_observer_logging(webdriver: utils_seleniumxp._WebDriver, enabled: bool = True) -> None:
    """
    set_dom_observer_logging - enable or disable DOM observer console logging if installed else None

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object
        enabled (bool): switch for logging on/off
    """
    if check_dom_observer(webdriver):
        webdriver.execute_script("""
            if (window.__domActivity) {
                window.__domActivity.logging = arguments[0];
            }
        """,
        enabled)

# wait for DOM quiet
def wait_for_dom_quiet(webdriver: utils_seleniumxp._WebDriver, quiet_ms: int = 500, timeout: float = 15) -> None:
    """
    wait_for_dom_quiet - wait for quiet DOM i.e. no DOM change within quiet period if DOM observer installed

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object
        quiet_ms (int): ms DOM should be quiet. Defaults to 500.
        timeout (float): timeout period. Defaults to 15
    """

    if timeout * 1000 < quiet_ms:
        timeout = quiet_ms / 1000 + 1
    if check_dom_observer(webdriver):
        utils_seleniumxp.WebDriverWait(webdriver, timeout).until(
            lambda d: d.execute_script("return window.__domActivity && (Date.now() - window.__domActivity.lastMutation >= arguments[0]);", quiet_ms)
        )

def wait4DOMquiet(webdriver: utils_seleniumxp._WebDriver, quiet_ms: int = 500, timeout: float = 15) -> None:
    """
    wait4DOMquiet - wait for quiet DOM i.e. no DOM change within quiet period if DOM observer installed

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object
        quiet_ms (int): ms DOM should be quiet. Defaults to 500.
        timeout (float): timeout period. Defaults to 15
    """
    wait_for_dom_quiet(webdriver, quiet_ms, timeout)

# direct setattr instead of mixin-object but avoid name conflict
if not utils_seleniumxp.mixinactive:
    setattr(utils_seleniumxp._WebDriver, "wait_for_AJAX", wait_for_AJAX)
    setattr(utils_seleniumxp._WebDriver, "wait4AJAX", wait_for_AJAX)
    setattr(utils_seleniumxp._WebDriver, "wait_for_html_Lstable", wait_for_html_stable)
    setattr(utils_seleniumxp._WebDriver, "wait4HTMLstable", wait_for_html_stable)
    setattr(utils_seleniumxp._WebDriver, "register_dom_observer", register_dom_observer)
    setattr(utils_seleniumxp._WebDriver, "unregister_dom_observer", unregister_dom_observer)
    setattr(utils_seleniumxp._WebDriver, "install_dom_observer", install_dom_observer)
    setattr(utils_seleniumxp._WebDriver, "uninstall_dom_observer", uninstall_dom_observer)
    setattr(utils_seleniumxp._WebDriver, "check_dom_observer", check_dom_observer)
    setattr(utils_seleniumxp._WebDriver, "get_dom_observer_status", get_dom_observer_status)
    setattr(utils_seleniumxp._WebDriver, "set_dom_observer_logging", set_dom_observer_logging)
    setattr(utils_seleniumxp._WebDriver, "wait_for_dom_quiet", wait_for_dom_quiet)
    setattr(utils_seleniumxp._WebDriver, "wait4DOMquiet", wait_for_dom_quiet)

# extended wait for page load - source from ObeyTheTestingGoat
@contextlib.contextmanager
def wait_for_page_load(webdriver: utils_seleniumxp._WebDriver, timeout=10) -> Generator:
    """
    wait_for_page_load - wait routine with contextmanager from ObeyTheTestingGoat

    method checks for the staleness of the old page (i.e., that the new page has loaded)
    prior to moving forward with further actions. Therefore, it only works in situations
    where the URL changes between page loads.

    Usage:
    with self.wait_for_page_load():
        click a button or do whatever
    do the next thing that was failing before using this

    Args:
        webdriver (utils_seleniumxp._WebDriver): webdriver object
        timeout (int, optional): timeout. Defaults to 10.

    Return:
        (Generator): contextmanager generator
    """
    old_page = webdriver.find_element(utils_seleniumxp.By.TAG_NAME, 'html')
    yield
    utils_seleniumxp.WebDriverWait(webdriver, timeout).until(utils_seleniumxp.ExpectedConditions.staleness_of(old_page))

# direct setattr instead of mixin-object but avoid name conflict
if not utils_seleniumxp.mixinactive:
    setattr(utils_seleniumxp._WebDriver, "wait_for_page_load", wait_for_page_load)
