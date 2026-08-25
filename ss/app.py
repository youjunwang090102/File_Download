import streamlit as st
import fitz  # PyMuPDF
import os
import tempfile
from blind_watermark import WaterMark

class WebPDF_DRM:
    def __init__(self):
        self.owner_name = "MyExclusiveDRM"

    def apply_invisible_drm(self, input_pdf_path, secret_code, output_pdf_path, progress_bar, status_text):
        doc = fitz.open(input_pdf_path)
        temp_img_paths = []
        total_pages = len(doc)
        
        # 1. 將 PDF 轉為圖片並打入浮水印
        for i in range(total_pages):
            status_text.text(f"⏳ 正在處理第 {i+1}/{total_pages} 頁：植入隱藏防偽碼...")
            
            page = doc[i]
            # 轉換為高畫質圖片
            pix = page.get_pixmap(dpi=200)
            
            temp_img_path = f"temp_page_{i}.png"
            wm_img_path = f"wm_page_{i}.png"
            pix.save(temp_img_path)
            
            # 打入頻域盲浮水印
            bwm1 = WaterMark(password_wm=1, password_img=1)
            bwm1.read_img(temp_img_path)
            bwm1.read_wm(secret_code, mode='str')
            bwm1.embed(wm_img_path)
            
            temp_img_paths.append(wm_img_path)
            os.remove(temp_img_path)  # 刪除原圖
            
            # 更新進度條
            progress_bar.progress((i + 1) / total_pages)

        # 2. 重新組裝 PDF
        status_text.text("🔄 正在重新組裝高畫質加密 PDF，請稍候...")
        new_doc = fitz.open()
        for img_path in temp_img_paths:
            img = fitz.open(img_path)
            rect = img[0].rect
            pdfbytes = img.convert_to_pdf()
            img.close()
            
            imgPDF = fitz.open("pdf", pdfbytes)
            page = new_doc.new_page(width=rect.width, height=rect.height)
            page.show_pdf_page(rect, imgPDF, 0)
            os.remove(img_path)  # 刪除浮水印圖

        # 3. 寫入隱藏 Metadata
        metadata = new_doc.metadata
        metadata['author'] = self.owner_name
        metadata['keywords'] = f"DRM_LOCKED, ID:{secret_code}"
        new_doc.set_metadata(metadata)

        new_doc.save(output_pdf_path)
        new_doc.close()
        doc.close()
        status_text.text("✅ 處理完成！")


# ==========================================
# Streamlit 網頁介面設計
# ==========================================
st.set_page_config(page_title="專屬 PDF DRM 系統", page_icon="🔒", layout="centered")
st.title("🔒 專屬 PDF DRM 系統")
st.markdown("上傳 PDF 檔案並輸入防偽碼，系統將自動植入抗截圖的隱形盲浮水印。")

# 檔案上傳區
uploaded_file = st.file_uploader("📁 1. 選擇要保護的 PDF 檔案", type=["pdf"])

# 防偽碼輸入區
secret_code = st.text_input("🔑 2. 輸入專屬防偽碼 (如: User_001_Jerry)")

# 執行按鈕
if st.button("🚀 開始加密 PDF"):
    if uploaded_file is None:
        st.warning("⚠️ 請先上傳 PDF 檔案！")
    elif not secret_code:
        st.warning("⚠️ 請輸入防偽碼！")
    else:
        # 建立暫存資料夾來處理檔案，避免佔用雲端空間
        with tempfile.TemporaryDirectory() as temp_dir:
            input_path = os.path.join(temp_dir, "input.pdf")
            output_path = os.path.join(temp_dir, f"DRM_{secret_code}.pdf")
            
            # 將網頁上傳的檔案存到暫存區
            with open(input_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            # UI 元件：進度條與狀態文字
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            try:
                drm_tool = WebPDF_DRM()
                drm_tool.apply_invisible_drm(input_path, secret_code, output_path, progress_bar, status_text)
                
                st.success("🎉 PDF DRM 加密成功！請點擊下方按鈕下載：")
                
                # 讀取完成的檔案並提供下載按鈕
                with open(output_path, "rb") as f:
                    pdf_data = f.read()
                    
                st.download_button(
                    label="⬇️ 下載加密後的 PDF",
                    data=pdf_data,
                    file_name=f"{uploaded_file.name.replace('.pdf', '')}_DRM.pdf",
                    mime="application/pdf"
                )
                
            except Exception as e:
                st.error(f"❌ 發生錯誤：{str(e)}")
