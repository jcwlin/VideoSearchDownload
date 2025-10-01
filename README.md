# Video Search & Download Application

[English](#english) | [繁體中文](#繁體中文)

---

## English

### Overview

A powerful PyQt5-based desktop application for searching and downloading videos from **Pexels** and **Pixabay**. Features include advanced filtering, batch downloading, video preview, and dual-language support.

![Application Screenshot](screenshot.png)

### Features

#### 🎬 Video Search
- Search videos from **Pexels** and **Pixabay** using keywords
- Support for multiple video sources with a single interface
- Search both platforms simultaneously
- Auto-search all available pages
- Real-time search progress display
- Configurable search delay to respect API rate limits

#### 🎯 Advanced Filtering
- **Minimum duration filter**: Set minimum video length (default: 10 seconds)
- **Maximum duration filter**: Set maximum video length
- Custom duration range for precise results
- Filter applies during search for optimal performance

#### 📥 Batch Download
- Download multiple videos at once
- Select individual videos or use "Select All" feature
- Real-time download progress bar
- Automatic retry mechanism for failed downloads
- Videos saved with source prefix (e.g., `pexels_video_12345.mp4`)

#### 👁️ Video Preview
- Double-click any video to preview
- Built-in video player with play/pause controls
- Preview medium-quality versions to save bandwidth
- Support for Pexels videos (Pixabay shows video info)

#### 🌐 Dual Language Support
- **English** and **繁體中文** (Traditional Chinese)
- Real-time language switching without restart
- Language preference saved automatically
- All UI elements fully translated

#### 🚀 Performance
- Multi-threaded search for faster results
- Asynchronous thumbnail loading
- Non-blocking UI during downloads
- Configurable search delays to avoid rate limits
- Stop search/download functionality

### Installation

#### Prerequisites
- Python 3.7 or higher
- pip package manager

#### Install Dependencies

```bash
# Clone the repository
git clone https://github.com/yourusername/VideoSearch.git
cd VideoSearch

# Install required packages
pip install -r requirements.txt
```

#### Required Packages
- PyQt5 >= 5.15.0
- PyQt5-multimedia >= 5.15.0
- requests >= 2.31.0
- beautifulsoup4 >= 4.12.0

### Usage

#### 1. Get API Keys

**Pexels API Key:**
1. Visit [Pexels API](https://www.pexels.com/api/)
2. Sign up for a free account
3. Copy your API key

**Pixabay API Key:**
1. Visit [Pixabay API](https://pixabay.com/api/docs/)
2. Sign up for a free account
3. Copy your API key

#### 2. Run the Application

```bash
python video_search_app.py
```

#### 3. Configure API Key

1. Select your preferred language (English/繁體中文)
2. Choose video source (Pexels or Pixabay)
3. Enter your API key
4. Click "Save"

#### 4. Search Videos

1. Enter search keyword (e.g., "nature", "city", "ocean")
2. Set search parameters:
   - Results per page (1-100)
   - Page number
   - Auto search all pages (optional)
   - Search both sites simultaneously (optional)
3. Set duration filters:
   - Minimum duration (seconds)
   - Maximum duration (seconds)
4. Click "Search Videos"

#### 5. Download Videos

1. Select videos from search results:
   - Click to select individual video
   - Ctrl+Click for multiple selection
   - Click "Select All Videos" for batch selection
2. Set download path (or use default: ~/Downloads/Videos)
3. Click "Download Selected Videos"
4. Monitor progress in the progress bar

#### 6. Preview Videos

- Double-click any video in the results list
- Use play/pause/stop controls
- Close preview when done

### Configuration

#### API Rate Limits

**Pexels:**
- 200 requests per hour
- Recommended delay: 3-5 seconds between requests

**Pixabay:**
- 100 requests per 60 seconds
- Recommended delay: 1-2 seconds between requests

#### Search Delay Settings

Adjust the "Search delay" spinner to control the time between API requests:
- Lower values = faster search but risk rate limiting
- Higher values = slower search but safer
- Default: 3 seconds

### Keyboard Shortcuts

- **Enter** (in keyword field): Start search
- **Ctrl+Click**: Multi-select videos
- **Double-click**: Preview video

### File Structure

```
VideoSearch/
├── video_search_app.py      # Main application
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── LICENSE                 # MIT License
├── api_keys.json           # Saved API keys (auto-generated)
├── config.json             # User preferences (auto-generated)
└── Downloads/              # Downloaded videos (user-specified)
```

### Troubleshooting

#### "Please set API Key first"
- Make sure you've entered a valid API key
- Click "Save" after entering the key
- API keys are stored in `api_keys.json`

#### "429 Too Many Requests"
- Increase the search delay setting
- Reduce results per page
- Wait a few minutes before searching again

#### Thumbnails not loading
- Check your internet connection
- Some thumbnails may be blocked by firewalls
- Application will show placeholder for failed thumbnails

#### Video preview not working (Pixabay)
- Pixabay videos may not be compatible with Qt's media player
- The application will show video information instead
- Download the video to view it in your preferred player

#### Download stuck or slow
- Check your internet connection
- Large video files may take time to download
- Check console output for detailed error messages

### Development

#### Running in Development Mode

```bash
# Activate virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run application
python video_search_app.py
```

#### Debug Mode

The application outputs debug information to the console. To see detailed logs:

```bash
python video_search_app.py 2>&1 | tee debug.log
```

### Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

**You are free to:**
- ✅ Use commercially
- ✅ Modify
- ✅ Distribute
- ✅ Use privately

**Attribution is appreciated but not required.**

### Credits

- **Pexels** - Video content provider
- **Pixabay** - Video content provider
- **PyQt5** - GUI framework
- Developer: [Your Name]

### Disclaimer

This application is a third-party tool and is not officially affiliated with Pexels or Pixabay. Please comply with their respective terms of service and content licenses when using downloaded videos.

**Content Licenses:**
- Pexels videos: [Pexels License](https://www.pexels.com/license/)
- Pixabay videos: [Pixabay Content License](https://pixabay.com/service/license/)

### Support

If you encounter any issues or have questions:
- Open an issue on [GitHub](https://github.com/yourusername/VideoSearch/issues)
- Check the [Troubleshooting](#troubleshooting) section
- Review console output for error messages

### Roadmap

- [ ] Support for additional video platforms
- [ ] Advanced search filters (orientation, color, category)
- [ ] Video editing capabilities
- [ ] Playlist management
- [ ] Download history tracking
- [ ] Custom naming templates

---

## 繁體中文

### 概述

基於 PyQt5 的強大桌面應用程序，用於從 **Pexels** 和 **Pixabay** 搜索和下載視頻。功能包括進階過濾、批量下載、視頻預覽和雙語支援。

### 功能特色

#### 🎬 視頻搜索
- 使用關鍵詞從 **Pexels** 和 **Pixabay** 搜索視頻
- 單一界面支援多個視頻來源
- 同時搜索兩個平台
- 自動搜索所有可用頁面
- 即時顯示搜索進度
- 可配置搜索延遲以遵守 API 速率限制

#### 🎯 進階過濾
- **最小時長過濾**：設定視頻最短長度（預設：10 秒）
- **最大時長過濾**：設定視頻最長長度
- 自定義時長範圍以獲得精確結果
- 搜索時即時應用過濾以優化性能

#### 📥 批量下載
- 一次下載多個視頻
- 選擇單個視頻或使用「全選所有視頻」功能
- 即時下載進度條
- 失敗自動重試機制
- 視頻以來源前綴保存（例如：`pexels_video_12345.mp4`）

#### 👁️ 視頻預覽
- 雙擊任意視頻即可預覽
- 內建視頻播放器，支援播放/暫停控制
- 預覽中等品質版本以節省頻寬
- 支援 Pexels 視頻（Pixabay 顯示視頻資訊）

#### 🌐 雙語支援
- **English** 和 **繁體中文**
- 即時語言切換，無需重啟
- 自動保存語言偏好
- 所有 UI 元素完全翻譯

#### 🚀 性能
- 多線程搜索以加快結果
- 異步縮略圖載入
- 下載時 UI 不阻塞
- 可配置搜索延遲以避免速率限制
- 停止搜索/下載功能

### 安裝

#### 前置需求
- Python 3.7 或更高版本
- pip 套件管理器

#### 安裝依賴

```bash
# 克隆倉庫
git clone https://github.com/yourusername/VideoSearch.git
cd VideoSearch

# 安裝必要套件
pip install -r requirements.txt
```

#### 必要套件
- PyQt5 >= 5.15.0
- PyQt5-multimedia >= 5.15.0
- requests >= 2.31.0
- beautifulsoup4 >= 4.12.0

### 使用方法

#### 1. 獲取 API 金鑰

**Pexels API Key:**
1. 訪問 [Pexels API](https://www.pexels.com/api/)
2. 註冊免費帳戶
3. 複製您的 API 金鑰

**Pixabay API Key:**
1. 訪問 [Pixabay API](https://pixabay.com/api/docs/)
2. 註冊免費帳戶
3. 複製您的 API 金鑰

#### 2. 運行應用程序

```bash
python video_search_app.py
```

#### 3. 配置 API Key

1. 選擇您偏好的語言（English/繁體中文）
2. 選擇視頻來源（Pexels 或 Pixabay）
3. 輸入您的 API 金鑰
4. 點擊「保存」

#### 4. 搜索視頻

1. 輸入搜索關鍵詞（例如：「自然」、「城市」、「海洋」）
2. 設定搜索參數：
   - 每頁結果 (1-100)
   - 頁數
   - 自動搜索所有頁面（可選）
   - 同時搜索兩個網站（可選）
3. 設定時長過濾：
   - 最小時長（秒）
   - 最大時長（秒）
4. 點擊「搜索視頻」

#### 5. 下載視頻

1. 從搜索結果中選擇視頻：
   - 點擊選擇單個視頻
   - Ctrl+點擊進行多選
   - 點擊「全選所有視頻」進行批量選擇
2. 設定下載路徑（或使用預設：~/Downloads/Videos）
3. 點擊「下載選中視頻」
4. 在進度條中監控進度

#### 6. 預覽視頻

- 雙擊結果列表中的任意視頻
- 使用播放/暫停/停止控制
- 完成後關閉預覽

### 配置

#### API 速率限制

**Pexels:**
- 每小時 200 次請求
- 建議延遲：3-5 秒

**Pixabay:**
- 每 60 秒 100 次請求
- 建議延遲：1-2 秒

#### 搜索延遲設置

調整「搜索延遲」微調器以控制 API 請求之間的時間：
- 較低值 = 更快搜索但可能觸發速率限制
- 較高值 = 較慢搜索但更安全
- 預設：3 秒

### 鍵盤快捷鍵

- **Enter**（在關鍵詞欄位中）：開始搜索
- **Ctrl+點擊**：多選視頻
- **雙擊**：預覽視頻

### 文件結構

```
VideoSearch/
├── video_search_app.py      # 主應用程序
├── requirements.txt         # Python 依賴
├── README.md               # 本文件
├── LICENSE                 # MIT 授權
├── api_keys.json           # 保存的 API 金鑰（自動生成）
├── config.json             # 用戶偏好設置（自動生成）
└── Downloads/              # 下載的視頻（用戶指定）
```

### 故障排除

#### 「請先設置 API Key」
- 確保您已輸入有效的 API 金鑰
- 輸入金鑰後點擊「保存」
- API 金鑰儲存在 `api_keys.json` 中

#### 「429 Too Many Requests」
- 增加搜索延遲設置
- 減少每頁結果數量
- 等待幾分鐘後再搜索

#### 縮略圖無法載入
- 檢查您的網路連接
- 某些縮略圖可能被防火牆阻擋
- 應用程序會為失敗的縮略圖顯示佔位符

#### 視頻預覽無法工作（Pixabay）
- Pixabay 視頻可能與 Qt 媒體播放器不相容
- 應用程序將顯示視頻資訊
- 下載視頻後在您偏好的播放器中查看

#### 下載卡住或緩慢
- 檢查您的網路連接
- 大視頻文件可能需要時間下載
- 查看控制台輸出以獲取詳細錯誤訊息

### 開發

#### 開發模式運行

```bash
# 啟動虛擬環境（推薦）
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安裝依賴
pip install -r requirements.txt

# 運行應用程序
python video_search_app.py
```

#### 除錯模式

應用程序會將除錯資訊輸出到控制台。查看詳細日誌：

```bash
python video_search_app.py 2>&1 | tee debug.log
```

### 技術架構

#### 核心技術
- **GUI Framework**: PyQt5
- **HTTP Requests**: requests library
- **Media Playback**: QMediaPlayer, QVideoWidget
- **Threading**: QThread for non-blocking operations
- **Data Format**: JSON for API responses and configuration

#### 主要類別
- `VideoSearchThread`: 處理視頻搜索的背景線程
- `VideoDownloadThread`: 處理視頻下載的背景線程
- `VideoThumbnailWidget`: 自定義縮略圖控件
- `VideoPreviewDialog`: 視頻預覽對話框
- `VideoSearchApp`: 主應用程序窗口

#### 設計模式
- **MVC Pattern**: 分離數據、視圖和控制邏輯
- **Signal-Slot**: PyQt 信號槽機制用於線程通信
- **Singleton**: API 金鑰管理
- **Factory**: 統一的視頻數據格式

### 貢獻

歡迎貢獻！請隨時提交 Pull Request。

1. Fork 此倉庫
2. 創建您的功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交您的更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 開啟 Pull Request

### 授權

本專案採用 **MIT License** 授權 - 詳見 [LICENSE](LICENSE) 文件。

**您可以自由地：**
- ✅ 商業使用
- ✅ 修改
- ✅ 分發
- ✅ 私人使用

**感謝標註出處，但非必須。**

### 致謝

- **Pexels** - 視頻內容提供商
- **Pixabay** - 視頻內容提供商
- **PyQt5** - GUI 框架
- 開發者：[Your Name]

### 免責聲明

本應用程序是第三方工具，與 Pexels 或 Pixabay 無官方關聯。使用下載的視頻時，請遵守各自的服務條款和內容授權。

**內容授權：**
- Pexels 視頻：[Pexels License](https://www.pexels.com/license/)
- Pixabay 視頻：[Pixabay Content License](https://pixabay.com/service/license/)

### 支援

如果您遇到任何問題或有疑問：
- 在 [GitHub](https://github.com/yourusername/VideoSearch/issues) 上開啟 issue
- 查看[故障排除](#故障排除)部分
- 檢查控制台輸出以獲取錯誤訊息

### 路線圖

- [ ] 支援更多視頻平台
- [ ] 進階搜索過濾（方向、顏色、類別）
- [ ] 視頻編輯功能
- [ ] 播放清單管理
- [ ] 下載歷史追蹤
- [ ] 自定義命名模板

---

## Screenshots

### Main Interface
![Main Interface](screenshots/main.png)

### English Interface
![English Interface](screenshots/english.png)

### Video Preview
![Video Preview](screenshots/preview.png)

### Batch Download
![Batch Download](screenshots/download.png)

---

## Version History

### v1.0.0 (2025-10-01)
- ✨ Initial release
- ✅ Pexels and Pixabay video search
- ✅ Duration filtering
- ✅ Batch download
- ✅ Video preview
- ✅ Dual language support (English/繁體中文)
- ✅ Multi-threaded search
- ✅ Thumbnail preview
- ✅ Stop search functionality
- ✅ Select all feature

---

## FAQ

**Q: Is this application free?**  
A: Yes, the application is completely free and open-source under MIT License.

**Q: Do I need to pay for API keys?**  
A: No, both Pexels and Pixabay offer free API keys.

**Q: Can I use downloaded videos commercially?**  
A: Yes, both Pexels and Pixabay provide royalty-free content for commercial use. Check their respective licenses for details.

**Q: Why can't I download music from Pixabay?**  
A: Pixabay doesn't provide a public music API, and web scraping is blocked by Cloudflare protection. You can manually download music from [Pixabay Music](https://pixabay.com/music/).

**Q: How do I report a bug?**  
A: Please open an issue on GitHub with detailed information about the problem, including error messages and steps to reproduce.

**Q: Can I request new features?**  
A: Absolutely! Open an issue on GitHub with your feature request.

---

**Star ⭐ this repository if you find it useful!**

For more information, visit the [GitHub repository](https://github.com/yourusername/VideoSearch).
