This CMYK feasibility pipeline uses research-backed constraints for real-time validation:

---

### 1. Ink Constraint (`L_ink`)
- **Method:** Checks if CMYK values exceed per-channel limits or total ink limit (TAC).
- **Formula:** `sum(C, M, Y, K) ≤ TAC_max`
- **Source:**  
  - *ICC Specification ICC.1:2010 (Profile version 4.3.0.0)*  
  - **Publisher:** International Color Consortium (ICC)  
  - **Link:** [www.color.org/specification/ICC1v43_2010-12.pdf](https://www.color.org/specification/ICC1v43_2010-12.pdf)

---

### 2. Smoothness Constraint (`L_smooth`)
- **Method:** Uses Gaussian smoothing followed by standard deviation thresholding to detect spatial noise or banding.
- **Key Technique:** `std(Gaussian_blur(channel)) < threshold`
- **Source:**  
  - *A Framework for Color Image Quality Assessment Based on Spatial and Color Analysis*  
  - **Authors:** X. Wu, X. Zhang  
  - **Conference:** IEEE ICIP 2006  
  - **Link:** (https://doi.org/10.1109/ICIP.2006.312831)

---

### 3. Gray Balance Constraint (`L_neutral`)
- **Method:** Evaluates gray regions by computing perceptual chroma difference ΔE in CIE Lab space.
- **Formula:** `ΔE_gray = sqrt(a*² + b*²)` (CIE76)
- **Source:**  
  - *The CIEDE2000 Color-Difference Formula: Implementation Notes...*  
  - **Authors:** G. Sharma, W. Wu, E. N. Dalal  
  - **Journal:** Color Research & Application, 2005  
  - **Link:** (https://doi.org/10.1002/col.20070)

---

