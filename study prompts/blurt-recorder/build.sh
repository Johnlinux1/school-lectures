#!/bin/zsh
set -euo pipefail
cd "${0:A:h}"

APP="BlurtRecorder.app"
rm -rf "$APP"
mkdir -p "$APP/Contents/MacOS"

cp Info.plist "$APP/Contents/Info.plist"
plutil -lint "$APP/Contents/Info.plist"

swiftc -O -target arm64-apple-macos13.0 \
  -framework Cocoa \
  -framework AVFoundation \
  -framework Carbon \
  BlurtRecorder.swift \
  -o "$APP/Contents/MacOS/BlurtRecorder"

codesign --force --deep --sign - "$APP"
codesign --verify --deep --strict "$APP"
echo "✅ Built and signed $APP"
