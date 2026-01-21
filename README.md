# Password Generator

A simple yet secure password generator built with Python and Tkinter. 

## About

Hey! I'm **Abid Hasan Anik**, and I made this password generator because I needed a quick way to create strong passwords without all the fancy bells and whistles. Sometimes you just need a solid, secure password generator that works right away.

This tool uses cryptographically secure random generation to create passwords that are actually secure. No fancy algorithms or complicated options - just good old reliable password generation.

## Features

- **Cryptographically secure**: Uses Python's `secrets` module instead of basic random
- **Guaranteed character types**: Always includes uppercase, lowercase, numbers, and symbols
- **Adjustable length**: 4 to 32 characters
- **Real-time strength indicator**: Shows how strong your password is
- **One-click copy**: Generate and copy to clipboard instantly
- **Clean interface**: Simple and easy to use

## How to Use

1. Run `python main.py`
2. Adjust the length slider to your desired password length
3. Click "Generate" to create a new password
4. Click "Copy" to copy it to your clipboard
5. Done!

## Requirements

- Python 3.6 or higher
- Tkinter (usually comes with Python)

## Building an Executable

Want to create a standalone .exe file? Just run:

```bash
python build_app.py
```

This will create an executable in the `dist` folder that you can run without having Python installed.

## Security

This generator uses cryptographically secure random number generation through Python's `secrets` module. Every password includes:
- At least one lowercase letter
- At least one uppercase letter  
- At least one number
- At least one special character

The characters are then securely shuffled to avoid predictable patterns.

## Why This Exists

I got tired of using weak passwords and wanted something simple that just works. No account creation, no cloud sync, no premium features - just a straightforward password generator that sits on your desktop and does its job well.

---

Made by **Abid Hasan Anik** 🔐