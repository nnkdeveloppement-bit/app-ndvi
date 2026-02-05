import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import tempfile
import os

# Configuration
st.set_page_config(page_title="NDVI Calculator", layout="centered")
st.title("🌱 NDVI Calculator - Simple Version")

# Upload section
st.header("1. Upload Your Data")
st.info("Upload RED and NIR bands as PNG/JPEG images")

col1, col2 = st.columns(2)
with col1:
    red_img = st.file_uploader("RED Band", type=['png', 'jpg', 'jpeg'])
with col2:
    nir_img = st.file_uploader("NIR Band", type=['png', 'jpg', 'jpeg'])

# Demo mode or real upload
if red_img and nir_img:
    # Read images
    from PIL import Image
    red_pil = Image.open(red_img).convert('L')
    nir_pil = Image.open(nir_img).convert('L')
    
    # Convert to numpy
    red_array = np.array(red_pil).astype(float)
    nir_array = np.array(nir_pil).astype(float)
    
    # Calculate NDVI
    st.header("2. Calculate NDVI")
    if st.button("🚀 Calculate NDVI", type="primary"):
        with st.spinner("Processing..."):
            # Simple NDVI calculation
            denominator = nir_array + red_array + 0.0001
            ndvi = (nir_array - red_array) / denominator
            
            # Display results
            st.header("3. Results")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Mean NDVI", f"{np.mean(ndvi):.3f}")
            with col2:
                st.metric("Max NDVI", f"{np.max(ndvi):.3f}")
            with col3:
                st.metric("Min NDVI", f"{np.min(ndvi):.3f}")
            
            # Visualization
            st.subheader("NDVI Map")
            fig, ax = plt.subplots(1, 3, figsize=(12, 4))
            
            ax[0].imshow(red_array, cmap='Reds')
            ax[0].set_title('RED Band')
            ax[0].axis('off')
            
            ax[1].imshow(nir_array, cmap='gray')
            ax[1].set_title('NIR Band')
            ax[1].axis('off')
            
            im = ax[2].imshow(ndvi, cmap='RdYlGn', vmin=-1, vmax=1)
            ax[2].set_title('NDVI Result')
            ax[2].axis('off')
            plt.colorbar(im, ax=ax[2])
            
            st.pyplot(fig)
            
            # Interpretation
            st.subheader("4. Interpretation")
            veg_percent = np.sum(ndvi > 0.2) / ndvi.size * 100
            if veg_percent > 60:
                st.success(f"🌿 **Healthy vegetation area** ({veg_percent:.1f}% vegetation)")
            elif veg_percent > 30:
                st.info(f"🌱 **Moderate vegetation** ({veg_percent:.1f}% vegetation)")
            else:
                st.warning(f"🏜️ **Sparse vegetation** ({veg_percent:.1f}% vegetation)")

else:
    # Demo section
    st.header("🎯 Quick Demo")
    if st.button("Try Demo with Sample Data"):
        # Create sample data
        np.random.seed(42)
        size = 200
        red_demo = np.random.rand(size, size) * 100 + 100
        nir_demo = np.random.rand(size, size) * 150 + 150
        nir_demo[50:150, 50:150] += 100  # Simulate vegetation patch
        
        # Calculate NDVI
        ndvi_demo = (nir_demo - red_demo) / (nir_demo + red_demo + 0.0001)
        
        # Show results
        fig, ax = plt.subplots(1, 3, figsize=(12, 4))
        ax[0].imshow(red_demo, cmap='Reds')
        ax[0].set_title('Demo RED')
        ax[0].axis('off')
        
        ax[1].imshow(nir_demo, cmap='gray')
        ax[1].set_title('Demo NIR')
        ax[1].axis('off')
        
        im = ax[2].imshow(ndvi_demo, cmap='RdYlGn', vmin=-1, vmax=1)
        ax[2].set_title('Demo NDVI')
        ax[2].axis('off')
        plt.colorbar(im, ax=ax[2])
        
        st.pyplot(fig)
        st.success("Demo completed! Now try with your own data.")

# Footer
st.markdown("---")
st.caption("Made with Streamlit | NDVI Calculator v1.0")