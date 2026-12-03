# Changelog

このファイルに、プロジェクトの主な変更を記録します。

このファイルは [Keep a Changelog](https://keepachangelog.com/ja/1.1.0/) の形式に基づき、
このプロジェクトは [Semantic Versioning](https://semver.org/lang/ja/) に準拠します。

## [1.3.0] - 2026-12-03

### Added

- 管理画面の GPIO タブから、4つのリレー出力ピンを設定できる機能を追加。
- RFC 5424 形式の Syslog over UDP 転送機能を追加。
- Syslog サーバーと UDP ポートを設定する Logging タブを追加。
- デバイス情報にファームウェアバージョン、ビルド番号、稼働時間を追加。

### Changed

- アプリケーションログの形式を、重要度と機能名のタグ付きに統一。
- Syslog のタイムスタンプに UTC を使用し、NTP 同期前は `-` を使用。
- Syslog 転送は初期状態で無効、UDP ポートの既定値は 514。
