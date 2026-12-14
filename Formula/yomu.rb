class Yomu < Formula
  desc "Lightweight editor for reading code and reviewing AI-written changes"
  homepage "https://github.com/dak2/yomu"
  version "0.1.0"
  license "MIT"

  on_macos do
    url "https://github.com/dak2/yomu/releases/download/v0.1.0/yomu-macos-arm64.tar.gz"
    sha256 "af28dac38cf7a6ab35217e0da348f04c27abb9df9578b411c824471df4e5a370"

    depends_on arch: :arm64
  end

  on_linux do
    url "https://github.com/dak2/yomu/releases/download/v0.1.0/yomu-linux-x86_64.tar.gz"
    sha256 "3d67ab645406cd8b605b741e427695157846ece5aa60bf6186626df0e846c727"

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
    assert_equal "yomu #{version}", shell_output("#{bin}/yomu --version").strip
  end
end
