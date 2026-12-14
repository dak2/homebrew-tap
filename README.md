# Homebrew tap for Yomu

[Yomu](https://github.com/dak2/yomu) is a lightweight code editor for reading and reviewing AI-written code.

## Install

```sh
brew install dak2/tap/yomu
yomu --version
yomu .
```

The formula installs prebuilt binaries for Apple Silicon macOS and x86-64 Linux. On macOS, the CLI links to the executable inside the app bundle under the formula's libexec directory. Linux requires X11 or Wayland and OpenGL.

## Upgrade

```sh
brew update
brew upgrade dak2/tap/yomu
```

## Maintenance

The sync workflow checks the latest stable Yomu release hourly. It verifies both archives against the release checksums before updating the formula. Run **Sync Yomu** manually in Actions to request an immediate check.

## License

[MIT](LICENSE)
