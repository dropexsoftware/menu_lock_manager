# User-Wise Menu Lock Manager

This Module will help you to secure all the menu items by setting access codes per user.

## Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [License](#license)
- [Credits](#credits)
- [Support](#support)
- [Screenshots](#screenshots)

## Features

- Secure individual menu items with an access code per user.
- Support two lock modes: Single Access Code and Multi Access Code.
- Single Access Code — one shared code for all selected menus.
- Multi Access Code — a separate access code for each secured menu.
- Secure specific data models in addition to menu items.
- Configurable from **Settings > Users & Companies > Users** on the **Menu Access Control** tab.

## Installation

1. Copy the `menu_lock_manager` folder into your Odoo addons path (e.g. `/custom_addons`).
2. Update the module list in Odoo.
3. Install the **Menu Access Manager** module from the Apps menu.

## Configuration

1. Go to **Settings > Users & Companies > Users**.
2. Open a user and switch to the **Menu Access Control** tab.
3. Choose the **Menu Access Code Type** (Single Access Code or Multi Access Code).
4. Enter the **Access Code** (for single code mode).
5. Select the menus to secure under **Single Access Code Menus** or **Multi Access Code Menus**.
6. Optionally select data models to secure under **Models to secure**.

## Usage

- When a user tries to access a locked menu, a popup dialog appears asking for the access code.
- Enter the correct access code to unlock and open the menu.
- If the code is incorrect, a "Password mismatch" warning is shown.
- Click **Cancel** to dismiss the dialog without opening the menu.

## License

AGPL-3

## Credits

**Author:** AI Apps Solutions

## Support

Bugs and feature requests are tracked on GitHub Issues.

## Screenshots

![Screenshot 1](static/description/assets/screenshots/Screenshot1.png)

![Screenshot 2](static/description/assets/screenshots/Screenshot2.png)

![Screenshot 3](static/description/assets/screenshots/Screenshot3.png)

![Screenshot 4](static/description/assets/screenshots/Screenshot4.png)

![Screenshot 5](static/description/assets/screenshots/Screenshot5.png)

![Screenshot 6](static/description/assets/screenshots/Screenshot6.png)