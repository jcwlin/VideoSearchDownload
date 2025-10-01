#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Video Search Application
使用 PyQt5 創建的視頻搜索和下載應用程式
支持從 Pexels 搜索和下載至少 10 秒的視頻
"""

import sys
import os
import json
import requests
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QLineEdit, QPushButton, 
                             QListWidget, QListWidgetItem, QProgressBar,
                             QMessageBox, QFileDialog, QTextEdit, QSplitter,
                             QGroupBox, QSpinBox, QCheckBox, QDialog, QDialogButtonBox,
                             QListWidgetItem, QFrame, QComboBox)
from PyQt5.QtCore import Qt, QThread, pyqtSignal, QUrl, QSize
from PyQt5.QtGui import QFont, QIcon, QPixmap, QPainter
from PyQt5.QtMultimedia import QMediaPlayer, QMediaContent
from PyQt5.QtMultimediaWidgets import QVideoWidget
import urllib.parse
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed


# 語言翻譯字典
TRANSLATIONS = {
    'en': {
        'app_title': 'Video Search & Download - Pexels & Pixabay',
        'api_settings': 'API Settings',
        'music_guide_btn': '📝 How to Download Pixabay Music?',
        'source': 'Source:',
        'api_key': 'API Key:',
        'api_key_placeholder_pexels': 'Enter Pexels API Key',
        'api_key_placeholder_pixabay': 'Enter Pixabay API Key',
        'save': 'Save',
        'api_info_pexels': 'Pexels API Limit: 200 requests/hour, recommend 3-5s delay',
        'api_info_pixabay': 'Pixabay API Limit: 100 requests/60s, recommend 1-2s delay',
        'search_settings': 'Search Settings',
        'keyword': 'Keyword:',
        'keyword_placeholder': 'Enter search keyword...',
        'results_per_page': 'Results per page:',
        'page': 'Page:',
        'auto_search_all': 'Auto search all pages',
        'search_both': 'Search both sites simultaneously',
        'search_delay': 'Search delay (sec):',
        'delay_info': 'Recommend 3-5s to avoid rate limits',
        'selection_info': 'Tip: Click to select, Ctrl+Click for multi-select, Double-click to preview',
        'filter_settings': 'Filter Settings',
        'min_duration': 'Min duration (sec):',
        'max_duration': 'Max duration (sec):',
        'search_video': 'Search Videos',
        'stop_search': 'Stop Search',
        'download_settings': 'Download Settings',
        'download_path': 'Download path:',
        'browse': 'Browse',
        'select_all': 'Select All Videos',
        'download_selected': 'Download Selected Videos',
        'log': 'Log',
        'search_results': 'Search Results',
        'no_selection': 'No videos selected',
        'selected_count': '{count} videos selected',
        'ready': 'Ready',
        'searching': 'Searching...',
        'downloading': 'Downloading...',
        'search_completed': 'Search completed',
        'download_completed': 'Download completed',
        'warning': 'Warning',
        'error': 'Error',
        'info': 'Information',
        'please_set_api_key': 'Please set API Key first',
        'please_enter_keyword': 'Please enter search keyword',
        'please_set_download_path': 'Please set download path',
        'download_complete_msg': 'Download completed!\nSuccessfully downloaded: {count} videos',
        'language': 'Language:',
        'duration': 'Duration:',
        'resolution': 'Resolution:',
        'artist': 'Artist:',
        'video_preview': 'Video Preview',
        'play': 'Play',
        'pause': 'Pause',
        'stop': 'Stop',
        'close': 'Close',
        'loading': 'Loading...',
        'load_failed': 'Load failed',
        'no_thumbnail': 'No thumbnail',
        'quit': 'Quit',
        'browse_folder': 'Select Download Directory',
    },
    'zh-TW': {
        'app_title': 'Video Search Downloading - Pexels & Pixabay',
        'api_settings': 'API 設置',
        'music_guide_btn': '📝 如何下載 Pixabay 音樂？',
        'source': '來源:',
        'api_key': 'API Key:',
        'api_key_placeholder_pexels': '請輸入 Pexels API Key',
        'api_key_placeholder_pixabay': '請輸入 Pixabay API Key',
        'save': '保存',
        'api_info_pexels': 'Pexels API 限制：每小時200次請求，建議延遲3-5秒',
        'api_info_pixabay': 'Pixabay API 限制：每60秒100次請求，建議延遲1-2秒',
        'search_settings': '搜索設置',
        'keyword': '關鍵詞:',
        'keyword_placeholder': '輸入搜索關鍵詞...',
        'results_per_page': '每頁結果:',
        'page': '頁數:',
        'auto_search_all': '自動搜索所有頁面',
        'search_both': '同時搜索兩個網站',
        'search_delay': '搜索延遲(秒):',
        'delay_info': '建議設置3-5秒以避免速率限制',
        'selection_info': '選擇提示：單擊選擇，Ctrl+單擊多選，雙擊預覽',
        'filter_settings': '過濾設置',
        'min_duration': '最小時長 (秒):',
        'max_duration': '最大時長 (秒):',
        'search_video': '搜索視頻',
        'stop_search': '停止搜索',
        'download_settings': '下載設置',
        'download_path': '下載路徑:',
        'browse': '瀏覽',
        'select_all': '全選所有視頻',
        'download_selected': '下載選中視頻',
        'log': '日誌',
        'search_results': '搜索結果',
        'no_selection': '未選中任何視頻',
        'selected_count': '已選中 {count} 個視頻',
        'ready': '準備就緒',
        'searching': '搜索中...',
        'downloading': '下載中...',
        'search_completed': '搜索完成',
        'download_completed': '下載完成',
        'warning': '警告',
        'error': '錯誤',
        'info': '信息',
        'please_set_api_key': '請先設置 API Key',
        'please_enter_keyword': '請輸入搜索關鍵詞',
        'please_set_download_path': '請設置下載路徑',
        'download_complete_msg': '批量下載完成！\n成功下載: {count} 個視頻',
        'language': '語言:',
        'duration': '時長:',
        'resolution': '分辨率:',
        'artist': '藝術家:',
        'video_preview': '視頻預覽',
        'play': '播放',
        'pause': '暫停',
        'stop': '停止',
        'close': '關閉',
        'loading': '載入中...',
        'load_failed': '載入失敗',
        'no_thumbnail': '無縮略圖',
        'quit': '退出',
        'browse_folder': '選擇下載目錄',
    }
}


class VideoSearchThread(QThread):
    """視頻搜索線程"""
    page_found = pyqtSignal(int, list)  # page, videos
    search_finished = pyqtSignal(list)  # all_videos
    search_error = pyqtSignal(str)  # error_message
    progress_updated = pyqtSignal(int, int)  # current_page, total_pages
    log_updated = pyqtSignal(str)  # log message
    
    def __init__(self, api_key, keyword, per_page, max_pages=100, delay=1, source="Pexels", media_type="視頻"):
        super().__init__()
        self.api_key = api_key
        self.keyword = keyword
        self.per_page = per_page
        self.max_pages = max_pages
        self.delay = delay
        self.source = source
        self.media_type = media_type
        self.should_stop = False
        
    def run(self):
        """執行搜索（單線程以避免API限制）"""
        try:
            all_videos = []
            page = 1
            
            while page <= self.max_pages and not self.should_stop:
                try:
                    self.log_updated.emit(f"正在搜索第 {page} 頁...")
                    videos = self.search_single_page(page)
                    
                    if videos:
                        all_videos.extend(videos)
                        self.page_found.emit(page, videos)
                        self.progress_updated.emit(page, self.max_pages)
                        page += 1
                        
                        # 添加延遲避免API限制
                        import time
                        time.sleep(self.delay)  # 使用用戶設置的延遲
                    else:
                        # 沒有更多視頻，停止搜索
                        self.log_updated.emit(f"第 {page} 頁沒有找到視頻，停止搜索")
                        break
                        
                except requests.exceptions.HTTPError as e:
                    if e.response.status_code == 429:
                        # 遇到速率限制，等待更長時間
                        wait_time = 5  # 增加到5秒
                        self.log_updated.emit(f"遇到速率限制，等待 {wait_time} 秒後重試...")
                        import time
                        time.sleep(wait_time)
                        continue
                    else:
                        self.search_error.emit(f"第 {page} 頁搜索失敗: {str(e)}")
                        break
                except Exception as e:
                    self.search_error.emit(f"第 {page} 頁搜索失敗: {str(e)}")
                    break
            
            self.search_finished.emit(all_videos)
            
        except Exception as e:
            self.search_error.emit(f"搜索失敗: {str(e)}")
            
    def search_single_page(self, page):
        """搜索單個頁面"""
        try:
            if self.source == "Pexels":
                return self.search_pexels_page(page)
            elif self.source == "Pixabay":
                if self.media_type == "音樂":
                    return self.search_pixabay_music_page(page)
                else:
                    return self.search_pixabay_page(page)
            else:
                raise ValueError(f"不支持的來源: {self.source}")
                
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 429:
                # 速率限制，重新拋出以便上層處理
                raise e
            else:
                raise e
        except Exception as e:
            raise e
            
    def search_pexels_page(self, page):
        """搜索 Pexels 單個頁面"""
        params = {
            'query': self.keyword,
            'per_page': self.per_page,
            'page': page
        }
        
        headers = {'Authorization': self.api_key}
        url = 'https://api.pexels.com/videos/search'
        
        response = requests.get(url, params=params, headers=headers)
        response.raise_for_status()
        
        data = response.json()
        videos = data.get('videos', [])
        
        # 轉換為統一格式
        formatted_videos = []
        for video in videos:
            formatted_video = {
                'id': video.get('id'),
                'duration': video.get('duration', 0),
                'width': video.get('width', 0),
                'height': video.get('height', 0),
                'image': video.get('image', ''),
                'video_files': video.get('video_files', []),
                'source': 'Pexels'
            }
            formatted_videos.append(formatted_video)
            
        return formatted_videos
    
    def search_pixabay_music_page(self, page):
        """搜索 Pixabay 音樂頁面"""
        params = {
            'key': self.api_key,
            'q': self.keyword,
            'per_page': min(self.per_page, 200),  # Pixabay 最大 200
            'page': page
        }
        
        url = 'https://pixabay.com/api/music/'
        
        response = requests.get(url, params=params)
        response.raise_for_status()
        
        data = response.json()
        music_items = data.get('hits', [])
        
        # 轉換為統一格式（類似視頻格式）
        formatted_music = []
        print(f"Pixabay API 返回 {len(music_items)} 首音樂")
        
        for music in music_items:
            # 獲取音樂文件信息
            music_files = []
            
            # Pixabay 音樂 API 返回不同格式的音檔
            if 'audio' in music:
                audio_info = music['audio']
                # 添加可用的音檔格式
                if 'url' in audio_info:
                    music_files.append({
                        'link': audio_info.get('url', ''),
                        'quality': 'original',
                        'size': audio_info.get('size', 0),
                        'bitrate': audio_info.get('bitrate', 0)
                    })
            
            # 如果沒有找到音檔，使用直接的 URL
            if not music_files and 'url' in music:
                music_files.append({
                    'link': music.get('url', ''),
                    'quality': 'default',
                    'size': 0,
                    'bitrate': 0
                })
            
            formatted_music_item = {
                'id': music.get('id'),
                'duration': music.get('duration', 0),
                'width': 0,  # 音樂沒有尺寸
                'height': 0,
                'image': music.get('picture_small', ''),  # 使用專輯圖片
                'video_files': music_files,  # 重用 video_files 欄位存儲音檔
                'source': 'Pixabay',
                'media_type': '音樂',
                'artist': music.get('artist', 'Unknown'),
                'tags': music.get('tags', '')
            }
            formatted_music.append(formatted_music_item)
        
        return formatted_music
        
    def search_pixabay_page(self, page):
        """搜索 Pixabay 單個頁面"""
        params = {
            'key': self.api_key,
            'q': self.keyword,
            'video_type': 'all',
            'per_page': min(self.per_page, 200),  # Pixabay 最大 200
            'page': page,
            'safesearch': 'true'
        }
        
        url = 'https://pixabay.com/api/videos/'
        
        response = requests.get(url, params=params)
        response.raise_for_status()
        
        data = response.json()
        videos = data.get('hits', [])
        
        # 轉換為統一格式
        formatted_videos = []
        print(f"Pixabay API 返回 {len(videos)} 個視頻")
        
        for video in videos:
            # 獲取所有質量的視頻文件
            video_files = video.get('videos', {})
            formatted_video_files = []
            
            # 按質量順序處理
            for quality in ['large', 'medium', 'small', 'tiny']:
                if quality in video_files and video_files[quality].get('url'):
                    quality_info = video_files[quality]
                    video_url = quality_info.get('url', '')
                    
                    # 調試信息
                    print(f"Pixabay 視頻質量 {quality}: {video_url}")
                    
                    formatted_video_files.append({
                        'link': video_url,
                        'width': quality_info.get('width', 0),
                        'height': quality_info.get('height', 0),
                        'quality': quality,
                        'size': quality_info.get('size', 0),
                        'thumbnail': quality_info.get('thumbnail', '')
                    })
            
            # 選擇最高質量的作為主要文件
            best_quality = formatted_video_files[0] if formatted_video_files else None
                
            formatted_video = {
                'id': video.get('id'),
                'duration': video.get('duration', 0),
                'width': best_quality.get('width', 0) if best_quality else 0,
                'height': best_quality.get('height', 0) if best_quality else 0,
                'image': best_quality.get('thumbnail', '') if best_quality else '',
                'video_files': formatted_video_files,
                'source': 'Pixabay'
            }
            formatted_videos.append(formatted_video)
            
        return formatted_videos
            
    def log_message(self, message):
        """記錄日誌消息（在線程中調用）"""
        # 這個方法會在線程中被調用，但日誌應該在主線程中顯示
        # 我們通過信號來傳遞消息
        pass
            
    def stop(self):
        """停止搜索"""
        self.should_stop = True
    
    def __del__(self):
        """析構函數 - 確保線程正確清理"""
        if hasattr(self, 'should_stop'):
            self.should_stop = True
        # 移除 wait() 調用，避免線程等待自己
        if self.isRunning():
            self.terminate()


class VideoThumbnailWidget(QWidget):
    """視頻縮略圖控件"""
    
    def __init__(self, video_data, parent=None):
        super().__init__(parent)
        self.video_data = video_data
        self.thumbnail_url = None
        self.thumbnail_pixmap = None
        self.init_ui()
        self.load_thumbnail()
        
    def init_ui(self):
        """初始化界面"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(5, 5, 5, 5)
        
        # 縮略圖標籤
        self.thumbnail_label = QLabel()
        self.thumbnail_label.setFixedSize(120, 80)
        self.thumbnail_label.setStyleSheet("border: 1px solid #ccc; background-color: #f0f0f0;")
        self.thumbnail_label.setAlignment(Qt.AlignCenter)
        self.thumbnail_label.setText("載入中...")
        layout.addWidget(self.thumbnail_label)
        
        # 媒體信息
        info_layout = QVBoxLayout()
        
        media_type = self.video_data.get('media_type', '視頻')
        
        # 時長
        duration = self.video_data.get('duration', 0)
        duration_label = QLabel(f"時長: {duration}s")
        duration_label.setFont(QFont("Arial", 8))
        info_layout.addWidget(duration_label)
        
        # 分辨率（只有視頻才顯示）
        if media_type != '音樂':
            width = self.video_data.get('width', 0)
            height = self.video_data.get('height', 0)
            resolution_label = QLabel(f"{width}x{height}")
            resolution_label.setFont(QFont("Arial", 8))
            info_layout.addWidget(resolution_label)
        else:
            # 音樂顯示藝術家
            artist = self.video_data.get('artist', 'Unknown')
            artist_label = QLabel(f"藝術家: {artist}")
            artist_label.setFont(QFont("Arial", 8))
            info_layout.addWidget(artist_label)
        
        # ID
        video_id = self.video_data.get('id', 'N/A')
        source = self.video_data.get('source', 'Unknown')
        id_label = QLabel(f"ID: {video_id} | 來源: {source}")
        id_label.setFont(QFont("Arial", 8))
        info_layout.addWidget(id_label)
        
        layout.addLayout(info_layout)
        
    def load_thumbnail(self):
        """載入縮略圖"""
        try:
            source = self.video_data.get('source', '')
            
            if source == 'Pexels':
                # Pexels: 使用 image 字段
                self.thumbnail_url = self.video_data.get('image', '')
            elif source == 'Pixabay':
                # Pixabay: 從 video_files 中獲取縮略圖
                video_files = self.video_data.get('video_files', [])
                if video_files:
                    # 選擇第一個文件的縮略圖
                    first_file = video_files[0]
                    self.thumbnail_url = first_file.get('thumbnail', '')
                else:
                    self.thumbnail_url = ''
            else:
                # 默認處理
                self.thumbnail_url = self.video_data.get('image', '')
            
            if self.thumbnail_url:
                # 在後台線程中載入縮略圖
                self.load_thumbnail_async()
            else:
                self.thumbnail_label.setText("無縮略圖")
                    
        except Exception as e:
            self.thumbnail_label.setText("載入失敗")
            
    def load_thumbnail_async(self):
        """異步載入縮略圖"""
        def load_image():
            try:
                # 添加 User-Agent 頭部，避免被拒絕
                headers = {
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
                }
                
                response = requests.get(self.thumbnail_url, timeout=10, headers=headers)
                if response.status_code == 200:
                    pixmap = QPixmap()
                    if pixmap.loadFromData(response.content):
                        # 縮放圖片到合適大小
                        scaled_pixmap = pixmap.scaled(120, 80, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                        self.thumbnail_pixmap = scaled_pixmap
                        # 在主線程中更新UI
                        self.thumbnail_label.setPixmap(scaled_pixmap)
                    else:
                        # 嘗試不同的圖片格式
                        self.try_alternative_formats(response.content)
                else:
                    self.thumbnail_label.setText(f"HTTP {response.status_code}")
            except requests.exceptions.Timeout:
                self.thumbnail_label.setText("超時")
            except requests.exceptions.RequestException as e:
                self.thumbnail_label.setText("網絡錯誤")
            except Exception as e:
                self.thumbnail_label.setText("載入失敗")
                
        # 在後台線程中執行
        import threading
        thread = threading.Thread(target=load_image)
        thread.daemon = True
        thread.start()
        
    def try_alternative_formats(self, content):
        """嘗試不同的圖片格式"""
        try:
            # 嘗試直接從內容創建圖片
            pixmap = QPixmap()
            if pixmap.loadFromData(content):
                scaled_pixmap = pixmap.scaled(120, 80, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                self.thumbnail_pixmap = scaled_pixmap
                self.thumbnail_label.setPixmap(scaled_pixmap)
            else:
                # 如果還是失敗，顯示默認圖標
                self.show_default_thumbnail()
        except Exception as e:
            self.show_default_thumbnail()
            
    def show_default_thumbnail(self):
        """顯示默認縮略圖"""
        # 創建一個簡單的默認圖標
        pixmap = QPixmap(120, 80)
        pixmap.fill(Qt.lightGray)
        
        painter = QPainter(pixmap)
        painter.setPen(Qt.black)
        painter.setFont(QFont("Arial", 10))
        painter.drawText(pixmap.rect(), Qt.AlignCenter, "視頻")
        painter.end()
        
        self.thumbnail_label.setPixmap(pixmap)


class VideoPreviewDialog(QDialog):
    """視頻預覽對話框"""
    
    def __init__(self, video_data, parent=None, language='zh-TW'):
        super().__init__(parent)
        self.video_data = video_data
        self.language = language
        self.init_ui()
    
    def tr(self, key):
        """翻譯函數"""
        return TRANSLATIONS.get(self.language, TRANSLATIONS['zh-TW']).get(key, key)
        
    def init_ui(self):
        """初始化預覽界面"""
        self.setWindowTitle(self.tr('video_preview'))
        self.setModal(True)
        self.resize(800, 600)
        
        layout = QVBoxLayout(self)
        
        # 視頻信息
        info_layout = QHBoxLayout()
        duration_text = self.tr('duration')
        resolution_text = self.tr('resolution')
        info_layout.addWidget(QLabel(f"ID: {self.video_data.get('id', 'N/A')}"))
        info_layout.addWidget(QLabel(f"{duration_text} {self.video_data.get('duration', 0)}s"))
        info_layout.addWidget(QLabel(f"{resolution_text} {self.video_data.get('width', 0)}x{self.video_data.get('height', 0)}"))
        layout.addLayout(info_layout)
        
        # 視頻播放器
        self.video_widget = QVideoWidget()
        self.video_layout = layout  # 保存佈局引用
        layout.addWidget(self.video_widget)
        
        # 媒體播放器
        self.media_player = QMediaPlayer()
        self.media_player.setVideoOutput(self.video_widget)
        
        # 連接錯誤信號
        self.media_player.error.connect(self.on_media_error)
        self.media_player.stateChanged.connect(self.on_state_changed)
        
        # 控制按鈕
        button_layout = QHBoxLayout()
        
        self.play_btn = QPushButton(self.tr('play'))
        self.play_btn.clicked.connect(self.toggle_play)
        button_layout.addWidget(self.play_btn)
        
        self.stop_btn = QPushButton(self.tr('stop'))
        self.stop_btn.clicked.connect(self.stop_video)
        button_layout.addWidget(self.stop_btn)
        
        button_layout.addStretch()
        
        # 關閉按鈕
        close_btn = QPushButton(self.tr('close'))
        close_btn.clicked.connect(self.accept)
        button_layout.addWidget(close_btn)
        
        layout.addLayout(button_layout)
        
        # 設置視頻源
        self.setup_video_source()
        
    def setup_video_source(self):
        """設置視頻源"""
        video_files = self.video_data.get('video_files', [])
        source = self.video_data.get('source', '')
        
        print(f"設置視頻源 - 來源: {source}, 視頻文件數量: {len(video_files)}")
        
        if video_files:
            preview_file = None
            
            if source == 'Pexels':
                # Pexels: 選擇中等質量的文件進行預覽
                for file_info in video_files:
                    if file_info.get('quality') == 'sd':  # 標準質量
                        preview_file = file_info
                        break
                
                if not preview_file:
                    # 如果沒有標準質量，選擇最小的文件
                    preview_file = min(video_files, key=lambda x: x.get('width', 0) * x.get('height', 0))
                    
            elif source == 'Pixabay':
                # Pixabay: 由於 QMediaPlayer 可能不支援，顯示提示信息
                self.show_pixabay_preview_info(video_files)
                return
                
            if preview_file:
                video_url = preview_file.get('link', '')
                print(f"視頻文件信息: {preview_file}")
                print(f"視頻URL: {video_url}")
                
                if video_url:
                    # 檢查 URL 格式
                    if video_url.startswith('http'):
                        print(f"設置視頻源: {video_url}")
                        media_content = QMediaContent(QUrl(video_url))
                        self.media_player.setMedia(media_content)
                        
                        # 檢查媒體是否設置成功
                        if self.media_player.media().isNull():
                            print("警告: 媒體設置失敗")
                        else:
                            print("媒體設置成功")
                    else:
                        print(f"無效的視頻URL格式: {video_url}")
                else:
                    print("視頻URL為空")
            else:
                print("沒有找到預覽文件")
        else:
            print("沒有視頻文件")
    
    def show_pixabay_preview_info(self, video_files):
        """顯示 Pixabay 視頻預覽信息"""
        # 隱藏視頻播放器
        self.video_widget.hide()
        
        # 創建信息顯示區域
        info_widget = QWidget()
        info_layout = QVBoxLayout(info_widget)
        
        # 標題
        title_label = QLabel("Pixabay 視頻預覽")
        title_label.setFont(QFont("Arial", 16, QFont.Bold))
        title_label.setAlignment(Qt.AlignCenter)
        info_layout.addWidget(title_label)
        
        # 說明文字
        desc_label = QLabel("由於技術限制，Pixabay 視頻無法在預覽窗口中播放。\n請使用下載功能獲取視頻文件。")
        desc_label.setFont(QFont("Arial", 12))
        desc_label.setAlignment(Qt.AlignCenter)
        desc_label.setWordWrap(True)
        info_layout.addWidget(desc_label)
        
        # 視頻信息
        info_label = QLabel("可用的視頻文件:")
        info_label.setFont(QFont("Arial", 12, QFont.Bold))
        info_layout.addWidget(info_label)
        
        # 視頻文件列表
        for i, file_info in enumerate(video_files):
            quality = file_info.get('quality', 'unknown')
            width = file_info.get('width', 0)
            height = file_info.get('height', 0)
            size = file_info.get('size', 0)
            
            file_label = QLabel(f"{i+1}. 質量: {quality}, 尺寸: {width}x{height}, 大小: {size} bytes")
            file_label.setFont(QFont("Arial", 10))
            info_layout.addWidget(file_label)
        
        # 替換視頻播放器
        self.video_widget.setParent(None)
        self.video_widget = info_widget
        self.video_layout.addWidget(self.video_widget)
        
        # 禁用播放按鈕
        self.play_btn.setEnabled(False)
        self.stop_btn.setEnabled(False)
                
    def toggle_play(self):
        """切換播放/暫停"""
        # 檢查是否為 Pixabay 視頻（播放按鈕已禁用）
        if not self.play_btn.isEnabled():
            return
            
        if self.media_player.state() == QMediaPlayer.PlayingState:
            self.media_player.pause()
            self.play_btn.setText(self.tr('play'))
        else:
            # 檢查媒體是否已加載
            if self.media_player.media().isNull():
                print("媒體未加載，嘗試重新設置")
                self.setup_video_source()
            
            self.media_player.play()
            self.play_btn.setText(self.tr('pause'))
            
    def stop_video(self):
        """停止播放"""
        # 檢查是否為 Pixabay 視頻（停止按鈕已禁用）
        if not self.stop_btn.isEnabled():
            return
            
        self.media_player.stop()
        self.play_btn.setText("播放")
        
    def on_media_error(self, error):
        """媒體錯誤處理"""
        error_string = self.media_player.errorString()
        print(f"媒體播放錯誤: {error_string}")
        print(f"錯誤代碼: {error}")
        
        # 獲取更詳細的錯誤信息
        source = self.video_data.get('source', '')
        video_files = self.video_data.get('video_files', [])
        
        error_details = f"無法播放視頻:\n{error_string}\n\n"
        error_details += f"視頻來源: {source}\n"
        error_details += f"視頻文件數量: {len(video_files)}\n"
        
        if video_files:
            error_details += "可用的視頻文件:\n"
            for i, file_info in enumerate(video_files):
                error_details += f"  {i+1}. 質量: {file_info.get('quality', 'unknown')}, "
                error_details += f"尺寸: {file_info.get('width', 0)}x{file_info.get('height', 0)}\n"
                error_details += f"     URL: {file_info.get('link', '')}\n"
        
        QMessageBox.warning(self, "播放錯誤", error_details)
        
    def on_state_changed(self, state):
        """媒體狀態改變"""
        if state == QMediaPlayer.LoadingMedia:
            print("正在加載媒體...")
        elif state == QMediaPlayer.LoadedMedia:
            print("媒體加載完成")
        elif state == QMediaPlayer.BufferingMedia:
            print("正在緩衝...")
        elif state == QMediaPlayer.BufferedMedia:
            print("緩衝完成")
        elif state == QMediaPlayer.EndOfMedia:
            print("播放結束")
            self.play_btn.setText(self.tr('play'))
        
    def closeEvent(self, event):
        """關閉事件"""
        self.media_player.stop()
        super().closeEvent(event)


class VideoDownloadThread(QThread):
    """視頻下載線程"""
    progress_updated = pyqtSignal(int)
    download_finished = pyqtSignal(str, bool)  # filename, success
    status_updated = pyqtSignal(str)
    
    def __init__(self, video_url, filename, download_path):
        super().__init__()
        self.video_url = video_url
        self.filename = filename
        self.download_path = download_path
        
    def run(self):
        try:
            self.status_updated.emit(f"開始下載: {self.filename}")
            print(f"下載線程開始: {self.filename}")
            print(f"下載URL: {self.video_url}")
            
            # 創建下載目錄
            os.makedirs(self.download_path, exist_ok=True)
            file_path = os.path.join(self.download_path, self.filename)
            
            # 下載視頻
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            
            response = requests.get(self.video_url, stream=True, headers=headers, timeout=30)
            response.raise_for_status()
            
            total_size = int(response.headers.get('content-length', 0))
            downloaded_size = 0
            
            print(f"開始下載文件，總大小: {total_size} bytes")
            
            with open(file_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
                        downloaded_size += len(chunk)
                        
                        if total_size > 0:
                            progress = int((downloaded_size / total_size) * 100)
                            self.progress_updated.emit(progress)
                            
            print(f"下載完成: {file_path}")
            self.download_finished.emit(file_path, True)
            self.status_updated.emit(f"下載完成: {self.filename}")
            
        except Exception as e:
            print(f"下載失敗: {str(e)}")
            self.download_finished.emit("", False)
            self.status_updated.emit(f"下載失敗: {str(e)}")
    
    def __del__(self):
        """析構函數 - 確保線程正確清理"""
        # 移除 wait() 調用，避免線程等待自己
        if self.isRunning():
            self.terminate()


class VideoSearchApp(QMainWindow):
    """主應用程式窗口"""
    
    def __init__(self):
        super().__init__()
        self.api_key = ""
        self.current_source = "Pexels"
        self.download_thread = None
        self.search_thread = None
        self.pexels_thread = None
        self.pixabay_thread = None
        self.current_language = 'zh-TW'  # 默認繁體中文
        self.load_language_preference()  # 先載入語言設置
        self.init_ui()
        self.load_api_key()
    
    def tr(self, key):
        """翻譯函數"""
        return TRANSLATIONS.get(self.current_language, TRANSLATIONS['zh-TW']).get(key, key)
    
    def load_language_preference(self):
        """載入語言偏好"""
        try:
            if os.path.exists("config.json"):
                with open("config.json", "r", encoding="utf-8") as f:
                    config = json.load(f)
                    saved_lang = config.get('language', 'zh-TW')
                    self.current_language = saved_lang
                    if hasattr(self, 'language_combo'):
                        self.language_combo.setCurrentText('English' if saved_lang == 'en' else '繁體中文')
        except Exception as e:
            print(f"載入語言偏好失敗: {str(e)}")
    
    def save_language_preference(self, language):
        """保存語言偏好"""
        try:
            config = {}
            if os.path.exists("config.json"):
                with open("config.json", "r", encoding="utf-8") as f:
                    config = json.load(f)
            
            config['language'] = language
            
            with open("config.json", "w", encoding="utf-8") as f:
                json.dump(config, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"保存語言偏好失敗: {str(e)}")
    
    def on_language_changed(self, lang_text):
        """語言改變時的回調"""
        # 將顯示文字轉換為語言代碼
        new_lang = 'en' if lang_text == 'English' else 'zh-TW'
        
        if new_lang != self.current_language:
            self.current_language = new_lang
            self.save_language_preference(new_lang)
            
            # 即時更新界面文字
            self.refresh_ui_text()
    
    def refresh_ui_text(self):
        """刷新界面文字（語言切換時調用）"""
        # 更新視窗標題
        self.setWindowTitle(self.tr('app_title'))
        
        # 更新API設置組
        if hasattr(self, 'api_group'):
            self.api_group.setTitle(self.tr('api_settings'))
        if hasattr(self, 'music_help_btn'):
            self.music_help_btn.setText(self.tr('music_guide_btn'))
        if hasattr(self, 'save_btn'):
            self.save_btn.setText(self.tr('save'))
        
        # 更新搜索設置組
        if hasattr(self, 'search_group'):
            self.search_group.setTitle(self.tr('search_settings'))
        if hasattr(self, 'keyword_input'):
            self.keyword_input.setPlaceholderText(self.tr('keyword_placeholder'))
        if hasattr(self, 'auto_search_all_check'):
            self.auto_search_all_check.setText(self.tr('auto_search_all'))
        if hasattr(self, 'search_both_check'):
            self.search_both_check.setText(self.tr('search_both'))
        if hasattr(self, 'min_duration_check'):
            self.min_duration_check.setText(self.tr('min_duration'))
        if hasattr(self, 'max_duration_check'):
            self.max_duration_check.setText(self.tr('max_duration'))
        if hasattr(self, 'search_btn'):
            self.search_btn.setText(self.tr('search_video'))
        if hasattr(self, 'stop_btn'):
            self.stop_btn.setText(self.tr('stop_search'))
        
        # 更新下載設置組
        if hasattr(self, 'download_group'):
            self.download_group.setTitle(self.tr('download_settings'))
        if hasattr(self, 'select_all_btn'):
            self.select_all_btn.setText(self.tr('select_all'))
        if hasattr(self, 'download_btn'):
            self.download_btn.setText(self.tr('download_selected'))
        
        # 更新日誌組
        if hasattr(self, 'log_group'):
            self.log_group.setTitle(self.tr('log'))
        
        # 更新搜索結果
        if hasattr(self, 'results_label'):
            self.results_label.setText(self.tr('search_results'))
        if hasattr(self, 'selection_info'):
            self.selection_info.setText(self.tr('no_selection'))
        
        # 更新API信息
        self.on_source_changed(self.current_source)
        
        # 更新狀態欄
        self.statusBar().showMessage(self.tr('ready'))
        
        # 更新退出按鈕
        if hasattr(self, 'quit_btn'):
            self.quit_btn.setText(self.tr('quit'))
        
    def init_ui(self):
        """初始化用戶界面"""
        self.setWindowTitle(self.tr('app_title'))
        self.setGeometry(100, 100, 1000, 700)
        
        # 創建中央窗口
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 主布局
        main_layout = QVBoxLayout(central_widget)
        
        # 標題
        title_label = QLabel("Video Search Downloading")
        title_label.setFont(QFont("Arial", 16, QFont.Bold))
        title_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title_label)
        
        # 創建分割器
        splitter = QSplitter(Qt.Horizontal)
        main_layout.addWidget(splitter)
        
        # 左側面板 - 搜索控制
        left_panel = self.create_search_panel()
        splitter.addWidget(left_panel)
        
        # 右側面板 - 結果顯示
        right_panel = self.create_results_panel()
        splitter.addWidget(right_panel)
        
        # 設置分割器比例
        splitter.setSizes([400, 600])
        
        # 狀態欄
        self.statusBar().showMessage(self.tr('ready'))
        
    def create_search_panel(self):
        """創建搜索控制面板"""
        panel = QWidget()
        layout = QVBoxLayout(panel)
        
        # 語言選擇（放在最上方）
        lang_layout = QHBoxLayout()
        lang_layout.addWidget(QLabel(self.tr('language')))
        self.language_combo = QComboBox()
        self.language_combo.addItems(['繁體中文', 'English'])
        self.language_combo.setCurrentText('繁體中文' if self.current_language == 'zh-TW' else 'English')
        self.language_combo.currentTextChanged.connect(self.on_language_changed)
        lang_layout.addWidget(self.language_combo)
        lang_layout.addStretch()
        layout.addLayout(lang_layout)
        
        # API 設置組
        self.api_group = QGroupBox(self.tr('api_settings'))
        api_layout = QVBoxLayout(self.api_group)
        
        # 媒體類型選擇（暫時移除音樂選項，因為 Pixabay 音樂 API 不可用）
        # type_layout = QHBoxLayout()
        # type_layout.addWidget(QLabel("媒體類型:"))
        # self.media_type_combo = QComboBox()
        # self.media_type_combo.addItems(["視頻"])
        # self.media_type_combo.currentTextChanged.connect(self.on_media_type_changed)
        # type_layout.addWidget(self.media_type_combo)
        # api_layout.addLayout(type_layout)
        
        # 移除音樂下載說明按鈕（用戶要求）
        # music_help_layout = QHBoxLayout()
        # self.music_help_btn = QPushButton(self.tr('music_guide_btn'))
        # self.music_help_btn.setStyleSheet("QPushButton { background-color: #9C27B0; color: white; padding: 5px; }")
        # self.music_help_btn.clicked.connect(self.show_music_download_guide)
        # music_help_layout.addWidget(self.music_help_btn)
        # api_layout.addLayout(music_help_layout)
        
        # 視頻來源選擇
        source_layout = QHBoxLayout()
        source_layout.addWidget(QLabel(self.tr('source')))
        self.source_combo = QComboBox()
        self.source_combo.addItems(["Pexels", "Pixabay"])
        self.source_combo.currentTextChanged.connect(self.on_source_changed)
        source_layout.addWidget(self.source_combo)
        api_layout.addLayout(source_layout)
        
        # API Key 輸入
        api_key_layout = QHBoxLayout()
        api_key_layout.addWidget(QLabel(self.tr('api_key')))
        self.api_key_input = QLineEdit()
        self.api_key_input.setPlaceholderText(self.tr('api_key_placeholder_pexels'))
        self.api_key_input.setEchoMode(QLineEdit.Password)
        api_key_layout.addWidget(self.api_key_input)
        
        self.save_btn = QPushButton(self.tr('save'))
        self.save_btn.clicked.connect(self.save_api_key)
        api_key_layout.addWidget(self.save_btn)
        
        api_layout.addLayout(api_key_layout)
        layout.addWidget(self.api_group)
        
        # 搜索設置組
        self.search_group = QGroupBox(self.tr('search_settings'))
        search_layout = QVBoxLayout(self.search_group)
        
        # 關鍵詞輸入
        keyword_layout = QHBoxLayout()
        keyword_layout.addWidget(QLabel(self.tr('keyword')))
        self.keyword_input = QLineEdit()
        self.keyword_input.setPlaceholderText(self.tr('keyword_placeholder'))
        self.keyword_input.returnPressed.connect(self.search_videos)
        keyword_layout.addWidget(self.keyword_input)
        
        search_layout.addLayout(keyword_layout)
        
        # 搜索參數
        params_layout = QHBoxLayout()
        params_layout.addWidget(QLabel(self.tr('results_per_page')))
        self.per_page_spin = QSpinBox()
        self.per_page_spin.setRange(1, 100)
        self.per_page_spin.setValue(100)  # 減少到10個，降低API負載
        params_layout.addWidget(self.per_page_spin)
        
        params_layout.addWidget(QLabel(self.tr('page')))
        self.page_spin = QSpinBox()
        self.page_spin.setRange(1, 100)
        self.page_spin.setValue(1)
        params_layout.addWidget(self.page_spin)
        
        # 自動搜索所有頁面選項
        self.auto_search_all_check = QCheckBox(self.tr('auto_search_all'))
        self.auto_search_all_check.setChecked(False)  # 默認關閉，避免過多請求
        params_layout.addWidget(self.auto_search_all_check)
        
        # 同時搜索兩個網站選項
        self.search_both_check = QCheckBox(self.tr('search_both'))
        self.search_both_check.setChecked(False)
        params_layout.addWidget(self.search_both_check)
        
        # 搜索延遲設置
        delay_layout = QHBoxLayout()
        delay_layout.addWidget(QLabel(self.tr('search_delay')))
        self.delay_spin = QSpinBox()
        self.delay_spin.setRange(1, 30)
        self.delay_spin.setValue(3)  # 默認3秒延遲
        self.delay_spin.setSuffix("s")
        delay_layout.addWidget(self.delay_spin)
        
        # 添加說明標籤
        delay_info = QLabel(self.tr('delay_info'))
        delay_info.setStyleSheet("color: #666; font-size: 10px;")
        delay_layout.addWidget(delay_info)
        search_layout.addLayout(delay_layout)
        
        # 添加選擇說明
        selection_info = QLabel(self.tr('selection_info'))
        selection_info.setStyleSheet("color: #4CAF50; font-size: 10px; font-weight: bold;")
        search_layout.addWidget(selection_info)
        
        # 添加API限制說明
        self.api_info = QLabel(self.tr('api_info_pexels'))
        self.api_info.setStyleSheet("color: #ff6b6b; font-size: 10px; font-weight: bold;")
        search_layout.addWidget(self.api_info)
        
        search_layout.addLayout(params_layout)
        
        # 過濾設置
        filter_layout = QVBoxLayout()
        
        # 最小時長
        min_duration_layout = QHBoxLayout()
        self.min_duration_check = QCheckBox(self.tr('min_duration'))
        self.min_duration_check.setChecked(True)
        min_duration_layout.addWidget(self.min_duration_check)
        
        self.min_duration_spin = QSpinBox()
        self.min_duration_spin.setRange(1, 300)
        self.min_duration_spin.setValue(10)
        min_duration_layout.addWidget(self.min_duration_spin)
        filter_layout.addLayout(min_duration_layout)
        
        # 最大時長
        max_duration_layout = QHBoxLayout()
        self.max_duration_check = QCheckBox(self.tr('max_duration'))
        self.max_duration_check.setChecked(False)
        max_duration_layout.addWidget(self.max_duration_check)
        
        self.max_duration_spin = QSpinBox()
        self.max_duration_spin.setRange(1, 600)
        self.max_duration_spin.setValue(60)
        max_duration_layout.addWidget(self.max_duration_spin)
        filter_layout.addLayout(max_duration_layout)
        
        search_layout.addLayout(filter_layout)
        
        # 搜索按鈕
        button_layout = QHBoxLayout()
        
        self.search_btn = QPushButton(self.tr('search_video'))
        self.search_btn.clicked.connect(self.search_videos)
        self.search_btn.setStyleSheet("QPushButton { background-color: #4CAF50; color: white; font-weight: bold; }")
        button_layout.addWidget(self.search_btn)
        
        self.stop_btn = QPushButton(self.tr('stop_search'))
        self.stop_btn.clicked.connect(self.stop_search)
        self.stop_btn.setEnabled(False)
        self.stop_btn.setStyleSheet("QPushButton { background-color: #f44336; color: white; font-weight: bold; }")
        button_layout.addWidget(self.stop_btn)
        
        search_layout.addLayout(button_layout)
        
        layout.addWidget(self.search_group)
        
        # 下載設置組
        self.download_group = QGroupBox(self.tr('download_settings'))
        download_layout = QVBoxLayout(self.download_group)
        
        # 下載路徑
        path_layout = QHBoxLayout()
        path_layout.addWidget(QLabel(self.tr('download_path')))
        self.download_path_input = QLineEdit()
        self.download_path_input.setText(os.path.expanduser("~/Downloads/Videos"))
        path_layout.addWidget(self.download_path_input)
        
        browse_btn = QPushButton(self.tr('browse'))
        browse_btn.clicked.connect(self.browse_download_path)
        path_layout.addWidget(browse_btn)
        
        download_layout.addLayout(path_layout)
        
        # 下載按鈕區域
        download_btn_layout = QHBoxLayout()
        
        # 全選按鈕
        self.select_all_btn = QPushButton(self.tr('select_all'))
        self.select_all_btn.clicked.connect(self.select_all_videos)
        self.select_all_btn.setEnabled(False)
        self.select_all_btn.setStyleSheet("QPushButton { background-color: #4CAF50; color: white; font-weight: bold; }")
        download_btn_layout.addWidget(self.select_all_btn)
        
        # 下載按鈕
        self.download_btn = QPushButton(self.tr('download_selected'))
        self.download_btn.clicked.connect(self.download_selected_videos)
        self.download_btn.setEnabled(False)
        self.download_btn.setStyleSheet("QPushButton { background-color: #2196F3; color: white; font-weight: bold; }")
        download_btn_layout.addWidget(self.download_btn)
        
        download_layout.addLayout(download_btn_layout)
        
        # 進度條
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        download_layout.addWidget(self.progress_bar)
        
        layout.addWidget(self.download_group)
        
        # 日誌顯示
        self.log_group = QGroupBox(self.tr('log'))
        log_layout = QVBoxLayout(self.log_group)
        
        self.log_text = QTextEdit()
        self.log_text.setMaximumHeight(150)
        self.log_text.setReadOnly(True)
        log_layout.addWidget(self.log_text)
        
        layout.addWidget(self.log_group)
        
        # 添加退出按鈕（右下角）
        self.quit_btn = QPushButton(self.tr('quit'))
        self.quit_btn.clicked.connect(self.close)
        self.quit_btn.setStyleSheet("QPushButton { background-color: #607D8B; color: white; font-weight: bold; padding: 8px; }")
        layout.addWidget(self.quit_btn)
        
        return panel
        
    def create_results_panel(self):
        """創建結果顯示面板"""
        panel = QWidget()
        layout = QVBoxLayout(panel)
        
        # 結果標題和選中信息
        header_layout = QHBoxLayout()
        
        self.results_label = QLabel(self.tr('search_results'))
        self.results_label.setFont(QFont("Arial", 12, QFont.Bold))
        header_layout.addWidget(self.results_label)
        
        header_layout.addStretch()
        
        self.selection_info = QLabel(self.tr('no_selection'))
        self.selection_info.setStyleSheet("color: #666; font-size: 11px;")
        header_layout.addWidget(self.selection_info)
        
        layout.addLayout(header_layout)
        
        # 視頻列表
        self.video_list = QListWidget()
        self.video_list.setSelectionMode(QListWidget.ExtendedSelection)  # 支持Ctrl多選
        self.video_list.itemClicked.connect(self.on_item_clicked)
        self.video_list.itemDoubleClicked.connect(self.preview_video)
        self.video_list.setViewMode(QListWidget.IconMode)  # 圖標模式
        self.video_list.setResizeMode(QListWidget.Adjust)  # 自動調整大小
        self.video_list.setGridSize(QSize(150, 150))  # 設置網格大小
        
        # 設置選中樣式
        self.video_list.setStyleSheet("""
            QListWidget {
                background-color: #f5f5f5;
                border: 1px solid #ddd;
                border-radius: 5px;
            }
            QListWidget::item {
                border: 2px solid transparent;
                border-radius: 8px;
                margin: 2px;
                background-color: white;
            }
            QListWidget::item:selected {
                border: 3px solid #2196F3;
                background-color: #E3F2FD;
            }
            QListWidget::item:hover {
                border: 2px solid #90CAF9;
                background-color: #F3E5F5;
            }
        """)
        
        layout.addWidget(self.video_list)
        
        # 搜索進度條
        self.search_progress = QProgressBar()
        self.search_progress.setVisible(False)
        layout.addWidget(self.search_progress)
        
        return panel
        
    def load_api_key(self):
        """載入保存的 API Key"""
        try:
            if os.path.exists("api_keys.json"):
                with open("api_keys.json", "r", encoding="utf-8") as f:
                    api_keys = json.load(f)
                    self.api_key = api_keys.get(self.current_source, "")
                    self.api_key_input.setText(self.api_key)
            elif os.path.exists("api_key.txt"):
                # 兼容舊版本
                with open("api_key.txt", "r", encoding="utf-8") as f:
                    self.api_key = f.read().strip()
                    self.api_key_input.setText(self.api_key)
        except Exception as e:
            self.log_message(f"載入 API Key 失敗: {str(e)}")
            
    def save_api_key(self):
        """保存 API Key"""
        try:
            self.api_key = self.api_key_input.text().strip()
            
            # 載入現有的 API Keys
            api_keys = {}
            if os.path.exists("api_keys.json"):
                with open("api_keys.json", "r", encoding="utf-8") as f:
                    api_keys = json.load(f)
            
            # 更新當前來源的 API Key
            api_keys[self.current_source] = self.api_key
            
            # 保存到文件
            with open("api_keys.json", "w", encoding="utf-8") as f:
                json.dump(api_keys, f, ensure_ascii=False, indent=2)
                
            self.log_message(f"{self.current_source} API Key 已保存")
        except Exception as e:
            self.log_message(f"保存 API Key 失敗: {str(e)}")
            
    # 暫時移除音樂相關功能（Pixabay 音樂 API 不可用）
    # def on_media_type_changed(self, media_type):
    #     """媒體類型改變時的回調"""
    #     print(f"媒體類型改變: {media_type}")
    #     
    #     # 根據媒體類型調整來源選項
    #     self.source_combo.clear()
    #     if media_type == "視頻":
    #         self.source_combo.addItems(["Pexels", "Pixabay"])
    #     elif media_type == "音樂":
    #         self.source_combo.addItems(["Pixabay"])  # 只有 Pixabay 提供音樂
    #         self.source_combo.setCurrentText("Pixabay")
    #     
    #     # 更新搜索提示
    #     self.update_search_ui_for_media_type(media_type)
    # 
    # def update_search_ui_for_media_type(self, media_type):
    #     """根據媒體類型更新搜索界面"""
    #     if media_type == "音樂":
    #         # 音樂不需要時長過濾
    #         self.min_duration_check.setEnabled(False)
    #         self.max_duration_check.setEnabled(False)
    #         self.search_both_check.setEnabled(False)  # 音樂只能從 Pixabay
    #     else:
    #         # 視頻需要時長過濾
    #         self.min_duration_check.setEnabled(True)
    #         self.max_duration_check.setEnabled(True)
    #         self.search_both_check.setEnabled(True)
    
    def on_source_changed(self, source):
        """來源改變時的回調"""
        self.current_source = source
        self.load_api_key()
        
        # 更新 API Key 輸入框的提示文字
        if source == "Pexels":
            self.api_key_input.setPlaceholderText(self.tr('api_key_placeholder_pexels'))
            self.api_info.setText(self.tr('api_info_pexels'))
        elif source == "Pixabay":
            self.api_key_input.setPlaceholderText(self.tr('api_key_placeholder_pixabay'))
            self.api_info.setText(self.tr('api_info_pixabay'))
            
    def browse_download_path(self):
        """瀏覽下載路徑"""
        path = QFileDialog.getExistingDirectory(self, self.tr('browse_folder'))
        if path:
            self.download_path_input.setText(path)
    
    def show_music_download_guide(self):
        """顯示 Pixabay 音樂下載指南"""
        guide_text = """
<h2 style='color: #9C27B0;'>🎵 Pixabay 音樂下載指南</h2>

<p><b>為什麼無法在應用中搜尋音樂？</b></p>
<p>Pixabay 目前<b>沒有提供公開的音樂 API</b>，且網站有 Cloudflare 保護，
無法通過程式自動抓取音樂資訊。</p>

<p><b>如何手動下載 Pixabay 音樂：</b></p>

<ol>
<li><b>訪問 Pixabay 音樂頁面</b><br>
    網址：<a href='https://pixabay.com/music/'>https://pixabay.com/music/</a>
</li>

<li><b>搜尋音樂</b><br>
    在搜尋框輸入關鍵詞（如：piano, jazz, calm）
</li>

<li><b>試聽音樂</b><br>
    點擊播放按鈕試聽音樂
</li>

<li><b>下載音樂</b><br>
    點擊「Download」按鈕即可免費下載 MP3 檔案<br>
    無需註冊，完全免費使用
</li>

<li><b>使用授權</b><br>
    Pixabay 音樂採用 <b>Pixabay Content License</b><br>
    可用於商業用途，無需署名（建議仍標註來源）
</li>
</ol>

<p><b>替代音樂平台（有 API 支援）：</b></p>
<ul>
<li>🎼 <b>Free Music Archive (FMA)</b> - freemusicarchive.org</li>
<li>🎸 <b>Jamendo</b> - jamendo.com</li>
<li>🎹 <b>ccMixter</b> - ccmixter.org</li>
<li>🎧 <b>Incompetech</b> - incompetech.com</li>
</ul>

<p style='color: #666;'><i>如果 Pixabay 未來提供音樂 API，
我們會立即添加到此應用中。</i></p>
        """
        
        msg = QMessageBox(self)
        msg.setWindowTitle("Pixabay 音樂下載指南")
        msg.setTextFormat(Qt.RichText)
        msg.setText(guide_text)
        msg.setIcon(QMessageBox.Information)
        msg.setStandardButtons(QMessageBox.Ok)
        msg.exec_()
            
    def log_message(self, message):
        """記錄日誌消息"""
        from datetime import datetime
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.append(f"[{timestamp}] {message}")
        self.log_text.verticalScrollBar().setValue(self.log_text.verticalScrollBar().maximum())
        
    def search_videos(self):
        """搜索視頻"""
        if not self.api_key:
            QMessageBox.warning(self, self.tr('warning'), self.tr('please_set_api_key'))
            return
            
        keyword = self.keyword_input.text().strip()
        if not keyword:
            QMessageBox.warning(self, self.tr('warning'), self.tr('please_enter_keyword'))
            return
            
        # 停止之前的搜索
        if self.search_thread and self.search_thread.isRunning():
            self.search_thread.stop()
            self.search_thread.wait()
            
        # 停止雙線程搜索
        if hasattr(self, 'pexels_thread') and self.pexels_thread and self.pexels_thread.isRunning():
            self.pexels_thread.stop()
            self.pexels_thread.wait()
            
        if hasattr(self, 'pixabay_thread') and self.pixabay_thread and self.pixabay_thread.isRunning():
            self.pixabay_thread.stop()
            self.pixabay_thread.wait()
            
        self.search_btn.setEnabled(False)
        self.search_btn.setText(self.tr('searching'))
        self.stop_btn.setEnabled(True)
        self.video_list.clear()
        
        try:
            if self.search_both_check.isChecked():
                # 同時搜索兩個網站
                self.start_dual_search(keyword)
            elif self.auto_search_all_check.isChecked():
                # 多線程搜索所有頁面
                self.start_multithread_search(keyword)
            else:
                # 搜索單頁
                self.search_single_page(keyword, self.page_spin.value())
                
        except Exception as e:
            QMessageBox.critical(self, "錯誤", f"搜索失敗: {str(e)}")
            self.log_message(f"搜索失敗: {str(e)}")
            self.search_btn.setEnabled(True)
            self.search_btn.setText(self.tr('search_video'))
            self.stop_btn.setEnabled(False)
            
    def start_multithread_search(self, keyword):
        """啟動多線程搜索"""
        self.search_progress.setVisible(True)
        self.search_progress.setValue(0)
        
        # 創建搜索線程
        max_pages = 20 if self.auto_search_all_check.isChecked() else 1  # 限制最大頁數
        
        self.search_thread = VideoSearchThread(
            self.api_key, 
            keyword, 
            self.per_page_spin.value(),
            max_pages,  # 限制最大頁數
            self.delay_spin.value(),  # 延遲時間
            self.current_source,  # 來源
            "視頻"  # 媒體類型（暫時固定為視頻）
        )
        
        # 連接信號
        self.search_thread.page_found.connect(self.on_page_found)
        self.search_thread.search_finished.connect(self.on_search_finished)
        self.search_thread.search_error.connect(self.on_search_error)
        self.search_thread.progress_updated.connect(self.on_search_progress)
        self.search_thread.log_updated.connect(self.log_message)
        
        # 啟動線程
        self.search_thread.start()
        
    def start_dual_search(self, keyword):
        """啟動雙網站搜索"""
        self.search_progress.setVisible(True)
        self.search_progress.setValue(0)
        
        # 創建兩個搜索線程
        max_pages = 5 if self.auto_search_all_check.isChecked() else 1  # 限制頁數避免過多請求
        
        # Pexels 搜索線程
        self.pexels_thread = VideoSearchThread(
            self.get_api_key("Pexels"), 
            keyword, 
            self.per_page_spin.value(),
            max_pages,
            self.delay_spin.value(),
            "Pexels"
        )
        
        # Pixabay 搜索線程
        self.pixabay_thread = VideoSearchThread(
            self.get_api_key("Pixabay"), 
            keyword, 
            self.per_page_spin.value(),
            max_pages,
            self.delay_spin.value(),
            "Pixabay"
        )
        
        # 連接 Pexels 線程信號
        self.pexels_thread.page_found.connect(self.on_page_found)
        self.pexels_thread.search_finished.connect(self.on_pexels_finished)
        self.pexels_thread.search_error.connect(self.on_search_error)
        self.pexels_thread.progress_updated.connect(self.on_dual_progress)
        self.pexels_thread.log_updated.connect(self.log_message)
        
        # 連接 Pixabay 線程信號
        self.pixabay_thread.page_found.connect(self.on_page_found)
        self.pixabay_thread.search_finished.connect(self.on_pixabay_finished)
        self.pixabay_thread.search_error.connect(self.on_search_error)
        self.pixabay_thread.progress_updated.connect(self.on_dual_progress)
        self.pixabay_thread.log_updated.connect(self.log_message)
        
        # 初始化完成狀態
        self.pexels_finished = False
        self.pixabay_finished = False
        
        # 啟動兩個線程
        self.pexels_thread.start()
        self.pixabay_thread.start()
        
        self.log_message("開始同時搜索 Pexels 和 Pixabay...")
        
    def get_api_key(self, source):
        """獲取指定來源的 API Key"""
        try:
            if os.path.exists("api_keys.json"):
                with open("api_keys.json", "r", encoding="utf-8") as f:
                    api_keys = json.load(f)
                    return api_keys.get(source, "")
            return ""
        except Exception:
            return ""
            
    def on_pexels_finished(self, videos):
        """Pexels 搜索完成"""
        self.pexels_finished = True
        self.log_message("Pexels 搜索完成")
        self.check_dual_search_complete()
        
    def on_pixabay_finished(self, videos):
        """Pixabay 搜索完成"""
        self.pixabay_finished = True
        self.log_message("Pixabay 搜索完成")
        self.check_dual_search_complete()
        
    def check_dual_search_complete(self):
        """檢查雙搜索是否完成"""
        if self.pexels_finished and self.pixabay_finished:
            self.search_btn.setEnabled(True)
            self.search_btn.setText(self.tr('search_video'))
            self.stop_btn.setEnabled(False)
            self.search_progress.setVisible(False)
            self.log_message("雙網站搜索完成")
            
    def on_dual_progress(self, current, total):
        """雙搜索進度更新"""
        # 簡單的進度計算，兩個線程各占50%
        progress = int((current / total) * 50)
        self.search_progress.setValue(progress)
        
    def on_page_found(self, page, videos):
        """頁面搜索完成"""
        self.log_message(f"第 {page} 頁找到 {len(videos)} 個視頻")
        # 實時添加視頻到列表
        self.add_videos_to_list(videos)
        
    def on_search_finished(self, all_videos):
        """搜索完成"""
        self.log_message(f"多線程搜索完成，總共找到 {len(all_videos)} 個視頻")
        self.search_btn.setEnabled(True)
        self.search_btn.setText("搜索視頻")
        self.stop_btn.setEnabled(False)
        self.search_progress.setVisible(False)
        
    def on_search_error(self, error_message):
        """搜索錯誤"""
        self.log_message(f"搜索錯誤: {error_message}")
        self.search_btn.setEnabled(True)
        self.search_btn.setText("搜索視頻")
        self.stop_btn.setEnabled(False)
        self.search_progress.setVisible(False)
        
    def on_search_progress(self, current, total):
        """搜索進度更新"""
        progress = int((current / total) * 100)
        self.search_progress.setValue(progress)
        self.log_message(f"搜索進度: {current}/{total} 頁")
        
    def stop_search(self):
        """停止搜索"""
        stopped = False
        
        # 停止單線程搜索
        if self.search_thread and self.search_thread.isRunning():
            self.log_message("正在停止搜索...")
            self.search_thread.stop()
            self.search_thread.wait()
            stopped = True
            
        # 停止雙線程搜索
        if hasattr(self, 'pexels_thread') and self.pexels_thread and self.pexels_thread.isRunning():
            self.pexels_thread.stop()
            self.pexels_thread.wait()
            stopped = True
            
        if hasattr(self, 'pixabay_thread') and self.pixabay_thread and self.pixabay_thread.isRunning():
            self.pixabay_thread.stop()
            self.pixabay_thread.wait()
            stopped = True
            
        if stopped:
            self.search_btn.setEnabled(True)
            self.search_btn.setText(self.tr('search_video'))
            self.stop_btn.setEnabled(False)
            self.search_progress.setVisible(False)
            self.log_message("搜索已停止")
        
    def add_videos_to_list(self, videos):
        """添加視頻到列表"""
        min_duration = self.min_duration_spin.value() if self.min_duration_check.isChecked() else 0
        max_duration = self.max_duration_spin.value() if self.max_duration_check.isChecked() else float('inf')
        
        for video in videos:
            duration = video.get('duration', 0)
            if duration >= min_duration and duration <= max_duration:
                # 創建自定義列表項
                source = video.get('source', 'Unknown')
                item = QListWidgetItem()
                item.setData(Qt.UserRole, video)
                item.setSizeHint(QSize(150, 150))
                
                # 創建縮略圖控件
                thumbnail_widget = VideoThumbnailWidget(video)
                item.setSizeHint(thumbnail_widget.sizeHint())
                
                # 添加到列表
                self.video_list.addItem(item)
                self.video_list.setItemWidget(item, thumbnail_widget)
        
        # 更新按鈕狀態
        self.update_button_states()
    
    def update_button_states(self):
        """更新按鈕狀態"""
        has_videos = self.video_list.count() > 0
        selected_count = len(self.video_list.selectedItems())
        
        # 全選按鈕：有視頻時啟用
        self.select_all_btn.setEnabled(has_videos)
        
        # 下載按鈕：有選中項目時啟用
        self.download_btn.setEnabled(selected_count > 0)
        if selected_count > 0:
            btn_text = self.tr('download_selected') + f" ({selected_count})"
            self.download_btn.setText(btn_text)
        else:
            self.download_btn.setText(self.tr('download_selected'))
    
    def select_all_videos(self):
        """全選所有視頻"""
        # 選擇所有項目
        self.video_list.selectAll()
        
        # 更新按鈕狀態
        self.update_button_states()
        
        # 顯示選中數量
        total_count = self.video_list.count()
        self.log_message(f"已全選 {total_count} 個視頻")
            
    def search_all_pages(self, keyword):
        """搜索所有頁面"""
        self.log_message(f"開始搜索關鍵詞: {keyword} (所有頁面)")
        
        all_videos = []
        page = 1
        per_page = self.per_page_spin.value()
        max_pages = 100  # 限制最大頁數
        
        while page <= max_pages:
            self.log_message(f"正在搜索第 {page} 頁...")
            
            try:
                # 構建 API 請求
                params = {
                    'query': keyword,
                    'per_page': per_page,
                    'page': page
                }
                
                headers = {'Authorization': self.api_key}
                url = 'https://api.pexels.com/videos/search'
                
                response = requests.get(url, params=params, headers=headers)
                response.raise_for_status()
                
                data = response.json()
                videos = data.get('videos', [])
                
                if not videos:
                    # 沒有更多視頻，停止搜索
                    self.log_message(f"第 {page} 頁沒有找到視頻，停止搜索")
                    break
                    
                all_videos.extend(videos)
                self.log_message(f"第 {page} 頁找到 {len(videos)} 個視頻")
                
                # 檢查是否還有更多頁面
                total_results = data.get('total_results', 0)
                if len(all_videos) >= total_results:
                    self.log_message(f"已搜索完所有 {total_results} 個視頻")
                    break
                    
                page += 1
                
                # 添加小延遲避免API限制
                import time
                time.sleep(0.1)
                
            except requests.exceptions.RequestException as e:
                self.log_message(f"第 {page} 頁搜索失敗: {str(e)}")
                break
                
        self.log_message(f"總共找到 {len(all_videos)} 個視頻")
        self.process_and_display_videos(all_videos)
        
    def search_single_page(self, keyword, page):
        """搜索單頁"""
        self.log_message(f"搜索關鍵詞: {keyword} (第 {page} 頁)")
        
        # 構建 API 請求
        params = {
            'query': keyword,
            'per_page': self.per_page_spin.value(),
            'page': page
        }
        
        headers = {'Authorization': self.api_key}
        url = 'https://api.pexels.com/videos/search'
        
        response = requests.get(url, params=params, headers=headers)
        response.raise_for_status()
        
        data = response.json()
        videos = data.get('videos', [])
        
        self.log_message(f"找到 {len(videos)} 個視頻")
        self.process_and_display_videos(videos)
        
    def process_and_display_videos(self, videos):
        """處理和顯示視頻列表"""
        # 使用新的添加方法
        self.add_videos_to_list(videos)
        
        # 統計符合條件的視頻
        min_duration = self.min_duration_spin.value() if self.min_duration_check.isChecked() else 0
        max_duration = self.max_duration_spin.value() if self.max_duration_check.isChecked() else float('inf')
        valid_count = 0
        
        for video in videos:
            duration = video.get('duration', 0)
            if duration >= min_duration and duration <= max_duration:
                valid_count += 1
                
        duration_filter = f"({min_duration}≤時長≤{max_duration}秒)" if self.max_duration_check.isChecked() else f"(≥{min_duration}秒)"
        self.log_message(f"符合條件 {duration_filter} 的視頻: {valid_count} 個")
            
    def on_item_clicked(self, item):
        """項目點擊事件處理"""
        # 更新按鈕狀態
        self.update_button_states()
        
        # 更新選中信息顯示
        selected_count = len(self.video_list.selectedItems())
        if selected_count > 0:
            sel_text = self.tr('selected_count').format(count=selected_count)
            self.selection_info.setText(sel_text)
            self.selection_info.setStyleSheet("color: #2196F3; font-size: 11px; font-weight: bold;")
        else:
            self.selection_info.setText(self.tr('no_selection'))
            self.selection_info.setStyleSheet("color: #666; font-size: 11px;")
        
    def preview_video(self, item):
        """預覽視頻"""
        video_data = item.data(Qt.UserRole)
        if video_data:
            preview_dialog = VideoPreviewDialog(video_data, self, self.current_language)
            preview_dialog.exec_()
        
    def download_selected_videos(self):
        """下載選中的視頻"""
        selected_items = self.video_list.selectedItems()
        if not selected_items:
            print("沒有選中任何視頻")
            return
            
        print(f"開始下載 {len(selected_items)} 個選中的視頻")
        
        download_path = self.download_path_input.text().strip()
        if not download_path:
            QMessageBox.warning(self, self.tr('warning'), self.tr('please_set_download_path'))
            return
            
        print(f"下載路徑: {download_path}")
        
        self.download_btn.setEnabled(False)
        self.select_all_btn.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        
        # 開始批量下載
        print("開始批量下載")
        self.download_videos_batch(selected_items, download_path)
        
    def download_videos_batch(self, selected_items, download_path):
        """批量下載視頻"""
        self.download_queue = selected_items.copy()
        self.downloaded_count = 0
        self.total_count = len(selected_items)
        
        print(f"批量下載初始化完成，總共 {self.total_count} 個視頻")
        
        # 開始下載第一個視頻
        self.download_next_video(download_path)
        
    def download_next_video(self, download_path):
        """下載下一個視頻"""
        print(f"下載下一個視頻，剩餘隊列: {len(self.download_queue)}")
        
        if not self.download_queue:
            # 所有視頻下載完成
            print("所有視頻下載完成")
            self.on_batch_download_finished()
            return
            
        item = self.download_queue.pop(0)
        video_data = item.data(Qt.UserRole)
        
        print(f"準備下載視頻: {video_data.get('id', 'unknown')}")
        
        # 獲取最高質量的視頻文件
        video_files = video_data.get('video_files', [])
        if not video_files:
            self.log_message(f"跳過視頻 {video_data.get('id', 'unknown')}: 沒有找到可下載的文件")
            print(f"跳過視頻 {video_data.get('id', 'unknown')}: 沒有找到可下載的文件")
            self.download_next_video(download_path)
            return
            
        # 選擇最高質量的文件
        best_file = max(video_files, key=lambda x: x.get('width', 0) * x.get('height', 0))
        video_url = best_file.get('link', '')
        
        print(f"選擇的視頻文件: {best_file}")
        print(f"下載URL: {video_url}")
        
        if not video_url:
            self.log_message(f"跳過視頻 {video_data.get('id', 'unknown')}: 下載鏈接無效")
            print(f"跳過視頻 {video_data.get('id', 'unknown')}: 下載鏈接無效")
            self.download_next_video(download_path)
            return
            
        # 生成文件名
        video_id = video_data.get('id', 'unknown')
        source = video_data.get('source', 'unknown').lower()
        media_type = video_data.get('media_type', '視頻')
        
        # 根據媒體類型設定副檔名
        if media_type == '音樂':
            extension = '.mp3'
            type_prefix = 'music'
        else:
            extension = '.mp4'
            type_prefix = 'video'
        
        filename = f"{source}_{type_prefix}_{video_id}{extension}"
        
        print(f"生成文件名: {filename}")
        
        # 更新進度條
        progress = int((self.downloaded_count / self.total_count) * 100)
        self.progress_bar.setValue(progress)
        
        # 啟動下載線程
        print(f"創建新的下載線程: {filename}")
        self.download_thread = VideoDownloadThread(video_url, filename, download_path)
        
        # 連接信號
        print("連接下載線程信號")
        self.download_thread.progress_updated.connect(self.on_single_download_progress)
        self.download_thread.download_finished.connect(lambda file_path, success: self.on_single_download_finished(file_path, success, download_path))
        self.download_thread.status_updated.connect(self.log_message)
        
        print(f"啟動線程下載: {filename}")
        self.download_thread.start()
        print(f"下載線程已啟動，線程ID: {id(self.download_thread)}")
        
    def on_single_download_progress(self, progress):
        """單個視頻下載進度更新"""
        print(f"下載進度更新: {progress}%")
        # 計算總體進度
        base_progress = int((self.downloaded_count / self.total_count) * 100)
        current_progress = int((progress / self.total_count))
        total_progress = base_progress + current_progress
        self.progress_bar.setValue(min(total_progress, 100))
        
    def on_single_download_finished(self, file_path, success, download_path):
        """單個視頻下載完成"""
        print(f"下載完成回調: success={success}, file_path={file_path}")
        
        self.downloaded_count += 1
        
        if success:
            self.log_message(f"下載完成 ({self.downloaded_count}/{self.total_count}): {os.path.basename(file_path)}")
            print(f"下載成功: {file_path}")
        else:
            self.log_message(f"下載失敗 ({self.downloaded_count}/{self.total_count})")
            print(f"下載失敗")
        
        # 使用 QTimer 延遲清理和下載下一個，確保當前線程完全結束
        print("設置延遲清理和下一個下載")
        from PyQt5.QtCore import QTimer
        QTimer.singleShot(100, lambda: self.continue_download(download_path))
    
    def continue_download(self, download_path):
        """繼續下載流程（在延遲後執行）"""
        print("執行延遲下載流程")
        
        # 清理下載線程
        if hasattr(self, 'download_thread') and self.download_thread:
            print("清理下載線程")
            # 斷開所有信號連接
            try:
                self.download_thread.progress_updated.disconnect()
            except:
                pass
            try:
                self.download_thread.download_finished.disconnect()
            except:
                pass
            try:
                self.download_thread.status_updated.disconnect()
            except:
                pass
            
            self.download_thread.deleteLater()
            self.download_thread = None
            print("下載線程已清理")
        
        # 繼續下載下一個
        print("繼續下載下一個視頻")
        self.download_next_video(download_path)
        
    def on_batch_download_finished(self):
        """批量下載完成"""
        print("批量下載完成")
        
        # 清理下載線程
        if hasattr(self, 'download_thread') and self.download_thread:
            print("清理下載線程")
            self.download_thread.deleteLater()
            self.download_thread = None
        
        self.download_btn.setEnabled(True)
        self.select_all_btn.setEnabled(True)
        self.progress_bar.setVisible(False)
        self.progress_bar.setValue(0)
        
        msg_text = self.tr('download_complete_msg').format(count=self.downloaded_count)
        QMessageBox.information(self, self.tr('info'), msg_text)
    
    def closeEvent(self, event):
        """關閉事件 - 確保所有線程正確停止"""
        self.log_message("正在關閉應用程序...")
        
        # 停止搜索線程
        if self.search_thread and self.search_thread.isRunning():
            self.log_message("停止搜索線程...")
            self.search_thread.stop()
            self.search_thread.wait(3000)  # 等待3秒
            if self.search_thread.isRunning():
                self.search_thread.terminate()
                self.search_thread.wait(1000)
        
        # 停止雙線程搜索
        if hasattr(self, 'pexels_thread') and self.pexels_thread and self.pexels_thread.isRunning():
            self.log_message("停止 Pexels 搜索線程...")
            self.pexels_thread.stop()
            self.pexels_thread.wait(3000)
            if self.pexels_thread.isRunning():
                self.pexels_thread.terminate()
                self.pexels_thread.wait(1000)
        
        if hasattr(self, 'pixabay_thread') and self.pixabay_thread and self.pixabay_thread.isRunning():
            self.log_message("停止 Pixabay 搜索線程...")
            self.pixabay_thread.stop()
            self.pixabay_thread.wait(3000)
            if self.pixabay_thread.isRunning():
                self.pixabay_thread.terminate()
                self.pixabay_thread.wait(1000)
        
        # 停止下載線程
        if self.download_thread and self.download_thread.isRunning():
            self.log_message("停止下載線程...")
            self.download_thread.wait(3000)
            if self.download_thread.isRunning():
                self.download_thread.terminate()
                self.download_thread.wait(1000)
        
        self.log_message("應用程序已安全關閉")
        super().closeEvent(event)


def main():
    """主函數"""
    app = QApplication(sys.argv)
    
    # 設置應用程式樣式
    app.setStyle('Fusion')
    
    # 創建主窗口
    window = VideoSearchApp()
    window.show()
    
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
