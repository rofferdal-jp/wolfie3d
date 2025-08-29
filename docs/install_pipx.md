# Installing pipx (Windows, macOS, Linux)

pipx is a tool to install and run Python applications in isolated environments. We use it to install uv.

## Windows (PowerShell)

1. Ensure Python 3.10+ is installed and on PATH.
2. Install pipx:

   - Using the official Windows installer script (recommended):
     
     ```powershell
     py -m pip install --user pipx
     py -m pipx ensurepath
     # Restart terminal (or run: $Env:PATH += ";$([Environment]::GetFolderPath('LocalApplicationData'))\Programs\Python\Scripts")
     ```

   - If `py` launcher is unavailable, use:
     
     ```powershell
     python -m pip install --user pipx
     python -m pipx ensurepath
     ```

3. Verify installation:

   ```powershell
   pipx --version
   ```

## macOS

- With Homebrew:

  ```bash
  brew install pipx
  pipx ensurepath
  ```

- With pip (user install):

  ```bash
  python3 -m pip install --user pipx
  python3 -m pipx ensurepath
  ```

## Linux

- Debian/Ubuntu (apt):

  ```bash
  sudo apt update && sudo apt install -y pipx
  pipx ensurepath
  ```

- Fedora (dnf):

  ```bash
  sudo dnf install -y pipx
  pipx ensurepath
  ```

- Arch (pacman):

  ```bash
  sudo pacman -S pipx
  pipx ensurepath
  ```

- Generic (pip user install):

  ```bash
  python3 -m pip install --user pipx
  python3 -m pipx ensurepath
  ```

## Next: Install uv

Once pipx is installed:

```bash
pipx install uv
```

Update uv later with:

```bash
pipx upgrade uv
```
