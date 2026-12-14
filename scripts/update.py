import hashlib
import re
import sys
from pathlib import Path

tag, directory = sys.argv[1:]
if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag):
    raise SystemExit("Expected a stable version tag")

version = tag[1:]
assets = Path(directory)
checks = (assets / "SHA256SUMS").read_text().splitlines()
base = f"https://github.com/dak2/yomu/releases/download/{tag}"


def checksum(platform):
    name = f"yomu-{platform}.tar.gz"
    digest = hashlib.sha256((assets / name).read_bytes()).hexdigest()
    if checks.count(f"{digest}  {name}") != 1:
        raise SystemExit(f"Checksum mismatch for {name}")
    return digest


formula = f'''class Yomu < Formula
  desc "Lightweight editor for reading code and reviewing AI-written changes"
  homepage "https://github.com/dak2/yomu"
  version "{version}"
  license "MIT"

  on_macos do
    url "{base}/yomu-macos-arm64.tar.gz"
    sha256 "{checksum('macos-arm64')}"

    depends_on arch: :arm64
  end

  on_linux do
    url "{base}/yomu-linux-x86_64.tar.gz"
    sha256 "{checksum('linux-x86_64')}"

    depends_on arch: :x86_64
  end

  def install
    if OS.mac?
      if File.directory?("Yomu.app")
        libexec.install "Yomu.app"
      else
        (libexec/"Yomu.app").install "Contents"
      end
      bin.install_symlink libexec/"Yomu.app/Contents/MacOS/yomu"
    else
      bin.install "yomu"
    end
  end

  test do
    assert_equal "yomu #{{version}}", shell_output("#{{bin}}/yomu --version").strip
  end
end
'''
Path("Formula/yomu.rb").write_text(formula)
