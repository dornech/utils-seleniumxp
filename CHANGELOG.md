# CHANGELOG



## [v1.4.1](https://github.com/dornech/utils-seleniumxp/releases/tag/v1.4.1)  (2026-12-21) 

### Bug fixes

- Adjust release-drafter.yml and draft.yml for v8 of GitHub release-drafter
(['7e1b7a4'](https://github.com/dornech/utils-seleniumxp/commit/7e1b7a4a4ad06eb22fdcdc06d2f6ef512d1b7fcc))
- Update github.com/maresb/hatch-vcs-footgun-example to version 2.0 - fix test_version.py
(['0f15193'](https://github.com/dornech/utils-seleniumxp/commit/0f151936f86f16a2e080d6b5189f71b82169130d))
- Update github.com/maresb/hatch-vcs-footgun-example to version 2.0 - fix version.py
(['2f3939d'](https://github.com/dornech/utils-seleniumxp/commit/2f3939d43718c5b75f0d316c2fe98eac7898a1cd))
- Improve type annotations and support for undetected-chromedriver
(['27d5452'](https://github.com/dornech/utils-seleniumxp/commit/27d5452d17130c607351c28589d1255628189c18))
- Update github.com/maresb/hatch-vcs-footgun-example to version 2.0
(['20d263f'](https://github.com/dornech/utils-seleniumxp/commit/20d263f11b3db284747baa84b704a226d3581146))
- Add "fetch-depth: 0" to checkout macro in GitHub Actions
(['c3a0a3d'](https://github.com/dornech/utils-seleniumxp/commit/c3a0a3d921826125207f0be22f4cf699ea01c434))

### Build system

- **deps**: Bump release-drafter/release-drafter from 7 to 8
 (['a1c523d'](https://github.com/dornech/utils-seleniumxp/commit/a1c523de5975429052a839070fb8627ca728b810))
- **deps**: Bump crazy-max/ghaction-github-labeler from 6.0.0 to 7.0.0
 (['d25bcc1'](https://github.com/dornech/utils-seleniumxp/commit/d25bcc19c2ebb2accb36c9354681747b87e343e6))
- **deps**: Fix dependabot.yml to avoid errors during execution
 (['e5ad35f'](https://github.com/dornech/utils-seleniumxp/commit/e5ad35fd01d758e8d5cd1a0c2c2f7d4d9a5b7922))

## [v1.4.0](https://github.com/dornech/utils-seleniumxp/releases/tag/v1.4.0)  (2026-11-29) 

### Features

- Implement interface for 3rd party 'smartwait' routines
(['a9ad083'](https://github.com/dornech/utils-seleniumxp/commit/a9ad0830384b21bc7f15a5a781dd0a62472ffaf7))

### Bug fixes

- Minor corrections in windowopen_logger.py and webelement_addon.py
(['f6837b9'](https://github.com/dornech/utils-seleniumxp/commit/f6837b9b324b3c5e0ae9422bd3cf8a9b9a450323))


## [v1.3.0](https://github.com/dornech/utils-seleniumxp/releases/tag/v1.3.0)  (2026-11-09) 

### Features

- Improved access to shadow DOM and reduce error-proneness for selector expressions
(['b5154e2'](https://github.com/dornech/utils-seleniumxp/commit/b5154e238c3a91fda57311d8b955fa4150d39b3d))
- Add wait function via DOM observer in JavaScript
(['c07e2d1'](https://github.com/dornech/utils-seleniumxp/commit/c07e2d1654cea1e0e686024aa4fc8e66458dcd42))

### Bug fixes

- Further correction of type annotations for docsig
(['4fba45d'](https://github.com/dornech/utils-seleniumxp/commit/4fba45d38a617f9b700f1a560b9f2dc2ab950084))
- Overrule mypy-check of hidden/protected attribute (safeguard to former Selenium error)
(['02e01d8'](https://github.com/dornech/utils-seleniumxp/commit/02e01d8a949a2c767afb62a056e59733ff0d4045))
- Dummy __init__.py required for subdirectory webdriver_addons (even not an own package) and further settings in pyproject.toml
(['7e3549e'](https://github.com/dornech/utils-seleniumxp/commit/7e3549efd35b5defb1aa6b64a08b27f2fde77708))
- Add missing caller stubs for new wait routines in mixin class, type annotation clean-ups
(['4e06594'](https://github.com/dornech/utils-seleniumxp/commit/4e06594ce81bbb8679346ee2d3a0a8d0bb4001e4))
- Reorganize code
(['3d3f052'](https://github.com/dornech/utils-seleniumxp/commit/3d3f052f8939f7fedbe1c58a6c9ec58086898ed0))
- Improve keywords and documentation
(['89653f1'](https://github.com/dornech/utils-seleniumxp/commit/89653f1330ee5c4af08f5137af322d4fe791fcc6))

### Chores

- Minor editorial changes
(['b230351'](https://github.com/dornech/utils-seleniumxp/commit/b230351e380fc2fba338c37b37276b74c64ebb26))


## [v1.2.0](https://github.com/dornech/utils-seleniumxp/releases/tag/v1.2.0)  (2026-09-29) 

### Features

- Template improvements and fixes - allow browser tests in GitHub Action by adding optional Chrome installer action
(['93c0e60'](https://github.com/dornech/utils-seleniumxp/commit/93c0e603f2a59df1c91ebd661b9839f033cc3e5c))
- Template improvements - reorganize/group tests, dependency check in pre-commit
(['fb94f3e'](https://github.com/dornech/utils-seleniumxp/commit/fb94f3e81d70e2a24545fe70838efe8f92e54a7c))
- Add optimized wait functionality, improve atexit-routine
(['29d0bdc'](https://github.com/dornech/utils-seleniumxp/commit/29d0bdc9dd62c5822da54d9388579e94284dcdfc))

### Bug fixes

- Further adjustment new ruff-version (RUF105) /2.
(['6cecac3'](https://github.com/dornech/utils-seleniumxp/commit/6cecac3693bb6820d0e5591655a4ac161ef16402))
- Further adjustment new ruff-version (RUF105)
(['b7b8070'](https://github.com/dornech/utils-seleniumxp/commit/b7b8070e9ea31d2962c7d136e2952896493cea11))
- Fix mypy error for typechecking browser-option in sessionhandling.py
(['43fe7aa'](https://github.com/dornech/utils-seleniumxp/commit/43fe7aa25e0260a34099de913e70e039501caec0))
- Error regarding ActionChain (subsequent error to correction of webdriver reference error)
(['9681615'](https://github.com/dornech/utils-seleniumxp/commit/96816155abcee8f8465991a5c08835b588e52cb2))
- Correct sessionhandling.py - activate smartwait must bei last step when opening session
(['91880ac'](https://github.com/dornech/utils-seleniumxp/commit/91880acb10f64c3201cc84430efbd12312e9065e))
- Adjustment new ruff-version, correction type annotations, correction for popup-logger
(['2171b8a'](https://github.com/dornech/utils-seleniumxp/commit/2171b8ac821c62a9b9f039bb30f8d6da5ef62c02))
- No testcases marked local considered in GitHub Action for build-test
(['24af8e2'](https://github.com/dornech/utils-seleniumxp/commit/24af8e2dc2090d80287427efd3ebcecff7f59957))
- Optimize GitHub actions resource usage, avoid especially very expensive macOS-actions
(['e76969f'](https://github.com/dornech/utils-seleniumxp/commit/e76969fba96a3f200f90b085d1df188e7d361a86))
- Correct pyproject.toml
(['44164d3'](https://github.com/dornech/utils-seleniumxp/commit/44164d3da9abf130df305eb3b5d2a2c7af067adb))
- Correct pyproject.toml
(['c2b1f25'](https://github.com/dornech/utils-seleniumxp/commit/c2b1f25a3af8670073423187b501435ba5717079))
- Get_Chrome_userdata_dir
(['e7a7ec9'](https://github.com/dornech/utils-seleniumxp/commit/e7a7ec998e615af5aa798f69f198559e91b6b3e1))
- Delete switch '--remote-debugging-pipe'
(['35773fa'](https://github.com/dornech/utils-seleniumxp/commit/35773faac68986f1472ea235a97c4060a07aadfb))
- Compatibility with undetected_chromedriver
(['74401f5'](https://github.com/dornech/utils-seleniumxp/commit/74401f5762836592d77439128a73bc2c7fb9a330))
- Adjust minimum Python version to 3.11 and other fixes
(['5fa7035'](https://github.com/dornech/utils-seleniumxp/commit/5fa703591b521e4bb844f92ee106cbc9bb4aa020))
- Update version.py
(['32fe754'](https://github.com/dornech/utils-seleniumxp/commit/32fe7544682e48af1fa041a76c530252889a65d5))
- Correct commitizen config
(['ef4683d'](https://github.com/dornech/utils-seleniumxp/commit/ef4683d8e7361105bb46d6fbbded188b1916183e))

### Testing


### Build system

- **deps**: Bump sigstore/gh-action-sigstore-python from 3.4.0 to 3.5.0
 (['494256f'](https://github.com/dornech/utils-seleniumxp/commit/494256f5a8c364f2561ee49492b60f9d7096750d))
- **deps**: Bump actions/setup-python from 6 to 7
 (['50dfbd5'](https://github.com/dornech/utils-seleniumxp/commit/50dfbd5d9fffad9df46734ca73627d4c072fdf24))
- **deps**: Bump actions/checkout from 6 to 7
 (['b4ad5ff'](https://github.com/dornech/utils-seleniumxp/commit/b4ad5ffaafad87db0c8226a65a10f2787ea61e8e))

### Chores

- Disable new docsig rules SIG305, SIG306 in pyproject.toml
(['3412cd7'](https://github.com/dornech/utils-seleniumxp/commit/3412cd75a428882b41042e58d3613ab1deacfbd2))


## [v1.1.0](https://github.com/dornech/utils-seleniumxp/releases/tag/v1.1.0)  (2026-06-18) 

### Features

- Window.open logger
(['e14cba8'](https://github.com/dornech/utils-seleniumxp/commit/e14cba80c6a692dcd12ba37de123295993ff3754))
- Switch from mkdocs and mkdocs-theme material to properdocs with theme materialx
(['a55c63c'](https://github.com/dornech/utils-seleniumxp/commit/a55c63cb4376f30fa08a3967929ebc8cb8d7047c))
- Two new webelement functions set_focus, check_visible
(['a1b7a6f'](https://github.com/dornech/utils-seleniumxp/commit/a1b7a6fff21591bc6a611a6ef95c09b93fb7d3d2))
- Implement support for multi-level shadow DOM
(['ac682ca'](https://github.com/dornech/utils-seleniumxp/commit/ac682ca1336a2bd96b866d76baab884e4c179faf))
- Rework on extension handling (adopt BiDi implementation / new WebExtension subobject)
(['49792a8'](https://github.com/dornech/utils-seleniumxp/commit/49792a8cfe185e89006b31ce5da541d9b5e58fc6))

### Bug fixes

- Corrections and edits related to Python version
(['dcfa80b'](https://github.com/dornech/utils-seleniumxp/commit/dcfa80b2b8b608324f1fd2166126408750ef1e23))
- Correct type annotation for new function set_focus /2.
(['bfe36a2'](https://github.com/dornech/utils-seleniumxp/commit/bfe36a26401e77d37a97a306b90cdc91c17b1abe))
- Correct type annotation for new function set_focus
(['e1d52fa'](https://github.com/dornech/utils-seleniumxp/commit/e1d52faf7b84ba8a57e215b6121ee103fb29a7db))
- Correct docstring for new function set_focus
(['c78147e'](https://github.com/dornech/utils-seleniumxp/commit/c78147eff7c5daeb4b1c077c23760ad660cbebcd))
- Update type annotations - do not use Callable, Optional and Union from typing.py any longer
(['4a0ce24'](https://github.com/dornech/utils-seleniumxp/commit/4a0ce24505bf9228e008c9c6c536089021cfea82))
- Update type annotations - do not use Callable, Optional and Union from typing.py any longer
(['39631cb'](https://github.com/dornech/utils-seleniumxp/commit/39631cb6c7735b4758a1f2997d8b259eabc57deb))
- Correct support for multi-level shadow DOM
(['79cbbe3'](https://github.com/dornech/utils-seleniumxp/commit/79cbbe3e1f67cc8b3ad06efe117e5265520f8448))
- Clean-ups sessionhandling.py
(['058a35c'](https://github.com/dornech/utils-seleniumxp/commit/058a35c6c13545208a124f4b0993083aafbd23a5))
- Minor improvements and edits webdriver_addon.py
(['fde1c48'](https://github.com/dornech/utils-seleniumxp/commit/fde1c4890e86875d8ff45e20e2f459bc5c49f6cd))
- Clean-up __init__.py
(['27c5e7e'](https://github.com/dornech/utils-seleniumxp/commit/27c5e7ed9e9e5bae0db1b8c5a03a26ee42208c07))

### Documentation


### Build system

- **deps**: Bump sigstore/gh-action-sigstore-python from 3.3.0 to 3.4.0
 (['efbf2d1'](https://github.com/dornech/utils-seleniumxp/commit/efbf2d13a408a9b4a58f7cd38f8c2a8979033271))
- **deps**: Bump codecov/codecov-action from 6 to 7
 (['3a54b45'](https://github.com/dornech/utils-seleniumxp/commit/3a54b4518e0288c296c80963ac4854494510c55e))
- **deps**: Bump actions/upload-pages-artifact from 4 to 5
 (['369dae6'](https://github.com/dornech/utils-seleniumxp/commit/369dae6c4d20e8ee76935ac7f7e39858936e9893))
- **deps**: Bump codecov/codecov-action from 5 to 6
 (['3e3efb0'](https://github.com/dornech/utils-seleniumxp/commit/3e3efb0ce8f6ce7750fca0e855064b47f164c173))
- **deps**: Bump sigstore/gh-action-sigstore-python from 3.2.0 to 3.3.0
 (['f020452'](https://github.com/dornech/utils-seleniumxp/commit/f020452f73e5ee8eb8a6bc76b28f09526b413224))
- **deps**: Bump actions/deploy-pages from 4 to 5
 (['16eb40d'](https://github.com/dornech/utils-seleniumxp/commit/16eb40d707bfafac44b5cc1c6d169cc9bc0a8125))
- **deps**: Bump release-drafter/release-drafter from 6 to 7
 (['0563e79'](https://github.com/dornech/utils-seleniumxp/commit/0563e799930a8b0f41c9f4cad3307c654a05b246))
- **deps**: Bump actions/upload-artifact from 6 to 7
 (['f3b0e2c'](https://github.com/dornech/utils-seleniumxp/commit/f3b0e2c2017fd0531b86678804baa577de23be0d))
- **deps**: Bump actions/download-artifact from 7 to 8
 (['84b0bce'](https://github.com/dornech/utils-seleniumxp/commit/84b0bce1977fc7fa9ae953971738bb4e07b230ea))
- **deps**: Bump crazy-max/ghaction-github-labeler from 5.3.0 to 6.0.0
 (['2a2285a'](https://github.com/dornech/utils-seleniumxp/commit/2a2285aa88df7bc188c3592544b01e0e8391ca9b))
- **deps**: Bump actions/upload-artifact from 5 to 6
 (['4304769'](https://github.com/dornech/utils-seleniumxp/commit/4304769bddfed52d38f16044f570aa0ec48a7f6e))
- **deps**: Bump actions/download-artifact from 6 to 7
 (['c577f73'](https://github.com/dornech/utils-seleniumxp/commit/c577f73863203c0fd37daf3ae1b0036a12258548))
- **deps**: Bump sigstore/gh-action-sigstore-python from 3.1.0 to 3.2.0
 (['01a984b'](https://github.com/dornech/utils-seleniumxp/commit/01a984bb468c224a25ac8d192cc96ddb1d8ae720))
- **deps**: Bump actions/checkout from 5 to 6
 (['74444c3'](https://github.com/dornech/utils-seleniumxp/commit/74444c3f94c1ed815a2f039d91f36cba3ae60971))
- Update pyproject.toml and GitHub Action for tests - minimum Python version 3.10
(['08eeed1'](https://github.com/dornech/utils-seleniumxp/commit/08eeed10a6771e48475c7a278d59d133c08860b0))
- **deps**: Bump actions/download-artifact from 5 to 6
 (['1b195eb'](https://github.com/dornech/utils-seleniumxp/commit/1b195ebab63305fb634ae2c41517a9b6d882e25d))
- **deps**: Bump sigstore/gh-action-sigstore-python from 3.0.1 to 3.1.0
 (['7939a99'](https://github.com/dornech/utils-seleniumxp/commit/7939a993c4da8fa8bfe91a0cd8821dc2efb1518e))
- **deps**: Bump actions/upload-artifact from 4 to 5
 (['b21d40a'](https://github.com/dornech/utils-seleniumxp/commit/b21d40acc097a64380168be4d77cc457bb387b47))
- Additional GitHub action - test documentation build
(['32d07d9'](https://github.com/dornech/utils-seleniumxp/commit/32d07d9f1225e92584aca262dfd1d957b5e75e22))


## [v1.0.0](https://github.com/dornech/utils-seleniumxp/releases/tag/v1.0.0)  (2025-10-28) 

### Features

- Check overlapped web elements
(['90a1b07'](https://github.com/dornech/utils-seleniumxp/commit/90a1b0750ef172c999e58e7ed9a5f284466d46fc))
- Include new version of hatch-vcs-footgun
(['2c9ae52'](https://github.com/dornech/utils-seleniumxp/commit/2c9ae52d329bfab98fe4cbbc3b254b0acdbca580))
- New method to determine CSS selector for webelement
(['cd91131'](https://github.com/dornech/utils-seleniumxp/commit/cd91131fe407a9eeed78f67e474e8f4a925dcb51))

### Bug fixes

- Final corrections and clean-up before publication
(['dc3c559'](https://github.com/dornech/utils-seleniumxp/commit/dc3c55960e47249af54eedca215ff0fc2dc87be1))
- Adjustments for commitizen tool-chain
(['7739bfc'](https://github.com/dornech/utils-seleniumxp/commit/7739bfcacedb0f18352b175bf28a4bb11212725b))
- Correct .pre-commit-config.yaml
(['443c759'](https://github.com/dornech/utils-seleniumxp/commit/443c7595dda3225076a6f981251a4fb79477ee98))
- Re-alignment with the-hatchlor-enhanced /2.
(['8900b00'](https://github.com/dornech/utils-seleniumxp/commit/8900b00c04c5d2b85eb8df74573ecbb97fc97249))
- Improve type annotation
(['7985e31'](https://github.com/dornech/utils-seleniumxp/commit/7985e31050c2d0b13bb9de8baa57d789c3ae9356))
- Correct annotations
(['430f67b'](https://github.com/dornech/utils-seleniumxp/commit/430f67bf80d58bf59b30352fff6ab5b4bd3f191e))
- Cleanup
(['1cd9fd8'](https://github.com/dornech/utils-seleniumxp/commit/1cd9fd8ed44e63cfae4788b1d8420707af52c0eb))
- Cruft settings
(['25f02f8'](https://github.com/dornech/utils-seleniumxp/commit/25f02f8bbc6570d6f739e4096f71b3b07e7f4fca))
- Re-alignment with the-hatchlor-enhanced
(['0e29e46'](https://github.com/dornech/utils-seleniumxp/commit/0e29e46f53e276ef0ce795593bff32631d0aaa07))
- Commit after clean-up
(['c8d628c'](https://github.com/dornech/utils-seleniumxp/commit/c8d628c906b3c6e68a29a06fb23d912433b64d83))

### Build system

- **deps**: Bump codecov/codecov-action from 4 to 5
 (['fc30fe3'](https://github.com/dornech/utils-seleniumxp/commit/fc30fe3f17d139687a7e173891588a54ad8fbed8))
- Initial commit
(['eba0fc6'](https://github.com/dornech/utils-seleniumxp/commit/eba0fc692343296539aacc479c013feba7acc274))

### Initial commit

