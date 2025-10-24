# 🚀 Quick Start Guide

Get your Interactive Hypothesis Testing Guide up and running in 3 easy steps!

## ⚡ Super Quick Start (Windows)

### Option 1: Using Batch Files (Easiest!)

1. **Double-click `install.bat`** to install dependencies
2. **Double-click `run_app.bat`** to start the application
3. The app will open automatically in your browser!

### Option 2: Using Command Line

1. Open Command Prompt or PowerShell in this folder
2. Run: `pip install -r requirements.txt`
3. Run: `streamlit run hypothesis_testing_app.py`

---

## 📋 Prerequisites

Make sure you have:
- ✅ Python 3.8+ installed ([Download here](https://www.python.org/downloads/))
- ✅ pip (comes with Python)
- ✅ Internet connection (for first-time package download)

To check if Python is installed:
```bash
python --version
```

---

## 🎯 First Time Use

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

This installs:
- streamlit (web app framework)
- numpy (numerical computing)
- matplotlib & seaborn (plotting)
- scipy (statistical functions)
- pandas (data manipulation)
- plotly (interactive charts)

### Step 2: Run the Application
```bash
streamlit run hypothesis_testing_app.py
```

### Step 3: Explore!
The app will open at `http://localhost:8501`

---

## 🧭 Navigation Guide

### Sidebar Menu

1. **🏠 Home** - Overview and most common tests
2. **📊 Basics & Distributions** - Learn fundamentals
   - Normal distributions
   - P-values
   - Critical regions
   - Q-Q plots
   
3. **⚠️ Errors & Power** - Understand statistical power
   - Type I & II errors
   - Power analysis
   - Sample size effects
   
4. **🧪 Statistical Tests** - Test comparisons and examples
   - t-tests
   - ANOVA
   - Chi-square
   - Interactive calculator
   
5. **📈 Effect Size & Sample Size** - Practical significance
   - Cohen's d
   - Sample size calculator
   - Power curves
   
6. **🔍 Advanced Concepts** - Expert topics
   - Multiple testing
   - Corrections (Bonferroni, FDR)
   - Common mistakes
   
7. **🎯 Test Selection Tool** - Find the right test
   - Interactive questionnaire
   - Get specific recommendations
   - Complete test details

---

## 💡 Tips for Best Experience

### 1. Use Interactive Features
- **Adjust sliders** to see how parameters change results
- **Try different values** to build intuition
- **Hover over charts** for detailed information

### 2. Follow the Learning Path
For beginners:
```
Home → Basics → Errors & Power → Statistical Tests
```

For experienced users:
```
Home → Test Selection Tool → Advanced Concepts
```

### 3. Experiment!
- Change effect sizes to see power changes
- Try different sample sizes
- Compare parametric vs. non-parametric tests
- See what happens with multiple testing

---

## 🔧 Troubleshooting

### Problem: "streamlit is not recognized"
**Solution:** Install dependencies first:
```bash
pip install -r requirements.txt
```

### Problem: "Port 8501 is already in use"
**Solution:** Either:
- Close the other Streamlit app, OR
- Use a different port:
```bash
streamlit run hypothesis_testing_app.py --server.port 8502
```

### Problem: Charts not loading
**Solution:**
- Refresh your browser (F5)
- Try a different browser (Chrome recommended)
- Clear browser cache

### Problem: App is slow
**Solution:**
- Close other programs
- Use a modern browser
- Check your internet connection

---

## 🎓 Learning Suggestions

### For Beginners
1. Start with **Basics & Distributions**
2. Read all the info boxes (blue backgrounds)
3. Play with the sliders to see what changes
4. Don't rush - take time to understand concepts

### For Students
1. Use **Test Selection Tool** for homework
2. Check **Statistical Tests** for formula references
3. Use **Sample Size Calculator** for study planning
4. Review **Common Mistakes** before exams

### For Researchers
1. Use **Test Selection Tool** for study design
2. Run **Power Analysis** before data collection
3. Review **Multiple Testing** for complex studies
4. Calculate **Effect Sizes** for reporting

---

## 📚 What You'll Learn

By the end of using this guide:

✅ Choose the right statistical test for any situation  
✅ Understand and calculate statistical power  
✅ Interpret p-values correctly  
✅ Calculate and report effect sizes  
✅ Plan adequate sample sizes  
✅ Avoid common statistical mistakes  
✅ Handle multiple testing situations  
✅ Check assumptions for statistical tests  

---

## 🆘 Need Help?

### In the App
- Look for **info boxes** (blue) - helpful tips
- Look for **warning boxes** (yellow) - important notes
- Look for **success boxes** (green) - results and recommendations

### Outside the App
- Read the full **README.md** for more details
- Check Python and package versions
- Ensure all dependencies are installed

---

## 🎉 You're Ready!

Just run:
```bash
streamlit run hypothesis_testing_app.py
```

Or double-click `run_app.bat`

**Have fun learning hypothesis testing!** 📊🎓

---

## ⌨️ Keyboard Shortcuts

While using the app:
- **F5** - Refresh page
- **Ctrl+C** (in terminal) - Stop the app
- **Ctrl+Shift+R** - Hard refresh (clear cache)

---

**Pro Tip:** Keep the terminal window open while using the app. You'll see status messages and any errors there.

Happy testing! 🚀

