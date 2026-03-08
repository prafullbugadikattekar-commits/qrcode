import streamlit as st
import qrcode
from PIL import Image
import io

# --- PAGE SETUP ---
st.set_page_config(page_title="Pro QR Generator", page_icon="📱")

st.title("📱 Pro QR Code Generator")
st.write("Turn any link, text, or Wi-Fi password into a custom QR code instantly.")

# --- USER INPUTS ---
data = st.text_input("Enter your Link or Text here:", "https://www.google.com")

st.markdown("### 🎨 Customize your QR Code")
col1, col2 = st.columns(2)

with col1:
    fill_color = st.color_picker("QR Code Color", "#1A1A1A")
with col2:
    back_color = st.color_picker("Background Color", "#FFFFFF")

st.markdown("### 🖼️ Add a Logo (Optional)")
logo_file = st.file_uploader("Upload a PNG or JPG image", type=["png", "jpg", "jpeg"])

# --- GENERATION LOGIC ---
if data:
    qr = qrcode.QRCode(
        version=1, 
        error_correction=qrcode.constants.ERROR_CORRECT_H, 
        box_size=10,
        border=4,
    )
    
    qr.add_data(data)
    qr.make(fit=True)

    # Generate the base image
    img = qr.make_image(fill_color=fill_color, back_color=back_color).convert('RGB')

    # --- LOGO EMBEDDING LOGIC ---
    if logo_file is not None:
        logo = Image.open(logo_file)
        
        # Calculate maximum logo size (about 1/4th of the QR code width)
        # If it gets bigger than this, the QR code might stop scanning!
        basewidth = int(img.size[0] / 4) 
        wpercent = (basewidth / float(logo.size[0]))
        hsize = int((float(logo.size[1]) * float(wpercent)))
        
        # Resize the logo smoothly
        logo = logo.resize((basewidth, hsize), Image.Resampling.LANCZOS)
        
        # Calculate the exact center coordinates
        pos = ((img.size[0] - logo.size[0]) // 2, (img.size[1] - logo.size[1]) // 2)
        
        # Paste the logo onto the QR code
        img.paste(logo, pos)

    # Convert to bytes for display/download
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    byte_im = buf.getvalue()

    st.markdown("---")
    
    # --- OUTPUT & DOWNLOAD ---
    left_co, cent_co, last_co = st.columns(3)
    with cent_co:
        st.image(byte_im, caption="Scan me!")
        
        st.download_button(
            label="💾 Download PNG",
            data=byte_im,
            file_name="my_custom_qr.png",
            mime="image/png",
            use_container_width=True
        )