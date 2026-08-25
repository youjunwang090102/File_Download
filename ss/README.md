# 🔒 專屬 PDF DRM 系統 (Web Version)

這是一個基於 Python 與 Streamlit 打造的 PDF 數位版權管理（DRM）系統。透過頻域隱寫術（Blind Watermarking），將專屬防偽碼隱藏於 PDF 的像素中，實現**抗截圖、抗轉檔**的版權追蹤功能。

## 功能特色
- **自動圖片化**：將 PDF 內容轉換為高畫質圖片，防止文字被直接複製或轉檔。
- **隱形盲浮水印**：在圖片頻域植入專屬防偽碼，肉眼不可見，即使截圖依然可追蹤。
- **隱藏 Metadata**：在 PDF 底層寫入追蹤標籤。
- **一鍵下載**：全網頁端操作，處理完畢後直接下載加密檔案。

## 雲端部署指南 (Streamlit Community Cloud)
1. 將本專案上傳至 GitHub。
2. 登入 [Streamlit Community Cloud](https://share.streamlit.io/)。
3. 選擇 `New app`，綁定此 GitHub Repository。
4. 設定 `Main file path` 為 `app.py`。
5. 點擊 Deploy 即可上線。
