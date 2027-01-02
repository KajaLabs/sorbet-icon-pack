<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="art/wordmark-dark.svg"><img src="art/wordmark-light.svg" width="380" alt="Sorbet Icons"></picture>

Pastel icon pack for Android launchers with over 11,000 icons.

[![Version](https://img.shields.io/github/v/release/KajaLabs/sorbet-icon-pack?style=flat-square&color=FF8FB8&labelColor=454C73&label=version)](https://github.com/KajaLabs/sorbet-icon-pack/releases/latest)
![Android 8+](https://img.shields.io/badge/Android-8%2B-7FE6DF?style=flat-square&labelColor=454C73&logo=android&logoColor=white)
![Icons](https://img.shields.io/badge/icons-11%2C000%2B-C3B5F7?style=flat-square&labelColor=454C73)
[![Requests](https://img.shields.io/github/issues/KajaLabs/sorbet-icon-pack?style=flat-square&color=FFB070&labelColor=454C73&label=requests)](https://github.com/KajaLabs/sorbet-icon-pack/issues)

[**Download version 5.35**](https://github.com/KajaLabs/sorbet-icon-pack/releases/download/v5.35/sorbet-icons-5.35.apk)

<br>

<img src="art/icons-sorbet.png" width="720" alt="24 icons in the Sorbet theme">

Sorbet

<img src="art/icons-gradient.png" width="720" alt="The same icons in the Soft gradient theme">

Soft gradient

</div>

## Features

- Two themes: flat colours or soft gradients
- Icon requests from inside the app, for missing icons or ones to redraw
- In-app updates

Over 180 icons are drawn for this pack. The rest are simpler and made automatically from open-source icon sets. More drawn icons are added gradually.

## Install

Requires Android 8 or newer and a launcher that supports icon packs.

1. Open the APK and allow installs from the browser if asked.
2. Choose Sorbet Icons in the launcher's icon settings.

For soft gradients, install Sorbet Gradient from the Style tab in the app and choose that instead.

## Requests

Use the Requests tab in the app, or [open a request here](https://github.com/KajaLabs/sorbet-icon-pack/issues/new?template=icon-request.yml).

## Building

Requires Python 3.10 or newer, JDK 17 and the Android SDK (API 34).

```sh
pip install -r icons/requirements.txt
python3 icons/icons.py
./gradlew :app:assembleDebug
```

The first two commands draw the icons. An app built this way is signed with another key, so it can't update an installed release.

[STYLE.md](STYLE.md) describes how the icons are drawn.

## Credits

[Lawnicons](https://github.com/LawnchairLauncher/lawnicons) (Apache 2.0) and [Simple Icons](https://github.com/simple-icons/simple-icons) (CC0). App names and logos belong to their owners.

## License

[GPL-3.0](LICENSE)

<br>

<div align="center">

<a href="https://github.com/KajaLabs"><picture><source media="(prefers-color-scheme: dark)" srcset="art/kajalabs-dark.png"><img src="art/kajalabs-light.png" width="180" alt="KajaLabs"></picture></a>

</div>
