# 📊 Interactive Hypothesis Testing Guide

A comprehensive, interactive web application for learning and applying hypothesis testing concepts with extensive visualizations.

## 🌟 Features

### 📚 Educational Content
- **Basics & Distributions**: Normal distributions, critical regions, p-values, Q-Q plots
- **Errors & Power**: Type I/II errors, statistical power, sample size planning
- **Statistical Tests**: Comprehensive guide to common tests (t-test, ANOVA, Chi-square, etc.)
- **Effect Size**: Cohen's d, practical significance, sample size calculators
- **Advanced Concepts**: Multiple testing corrections, common mistakes

### 📊 Interactive Visualizations
- Normal distribution with critical regions
- Type I & Type II error visualization
- P-value interpretation
- Effect size impact on power
- Cohen's d comparisons
- Power analysis curves
- Confidence interval coverage
- ANOVA comparisons
- Multiple testing problem
- Q-Q plots for normality
- And more!

### 🎯 Interactive Tools
- **Test Selection Tool**: Answer a few questions to get the right statistical test
- **Sample Size Calculator**: Determine required sample size for your study
- **Effect Size Calculator**: Calculate and interpret effect sizes
- **Multiple Testing Correction**: Bonferroni and FDR calculations

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Install Dependencies

Open your terminal/command prompt and run:

```bash
pip install -r requirements.txt
```

### Step 2: Run the Application

```bash
streamlit run hypothesis_testing_app.py
```

The application will automatically open in your default web browser at `http://localhost:8501`

## 📖 How to Use

1. **Navigate** using the sidebar menu on the left
2. **Explore** different sections to learn concepts
3. **Interact** with visualizations by adjusting sliders and parameters
4. **Use the Test Selection Tool** to find the right test for your research question

### Recommended Learning Path

1. Start with **🏠 Home** for an overview
2. Learn fundamentals in **📊 Basics & Distributions**
3. Understand errors in **⚠️ Errors & Power**
4. Explore specific tests in **🧪 Statistical Tests**
5. Learn about effect sizes in **📈 Effect Size & Sample Size**
6. Master advanced topics in **🔍 Advanced Concepts**
7. Use **🎯 Test Selection Tool** when you need to choose a test

## 🎨 Visual Elements

- **12+ Interactive Plotly Charts**
- **Color-coded sections** for easy navigation
- **Gradient headers** with modern styling
- **Real-time calculations** as you adjust parameters
- **Professional tooltips** and hover information

## 📊 Statistical Tests Covered

### Parametric Tests
- Independent samples t-test
- Paired samples t-test
- One-way ANOVA
- Repeated measures ANOVA
- Pearson correlation
- Linear regression
- Logistic regression

### Non-parametric Tests
- Mann-Whitney U test
- Wilcoxon signed-rank test
- Kruskal-Wallis test
- Friedman test
- Spearman correlation
- Chi-square test

## 🎓 Learning Outcomes

After using this guide, you will be able to:

✅ Understand hypothesis testing fundamentals  
✅ Distinguish between Type I and Type II errors  
✅ Calculate and interpret statistical power  
✅ Choose appropriate statistical tests for your data  
✅ Calculate and interpret effect sizes  
✅ Plan sample sizes for adequate power  
✅ Understand multiple testing corrections  
✅ Avoid common statistical mistakes  
✅ Interpret p-values and confidence intervals correctly  

## 🛠️ Troubleshooting

### Application won't start
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.8+)

### Port already in use
- Streamlit will automatically find another port
- Or specify a port: `streamlit run hypothesis_testing_app.py --server.port 8502`

### Visualizations not showing
- Try refreshing the browser
- Clear browser cache
- Check if JavaScript is enabled

## 📝 Tips for Best Experience

- Use a **modern browser** (Chrome, Firefox, Edge)
- **Expand to full screen** for better visualization experience
- **Adjust parameters** to see how they affect results
- **Read the info boxes** for additional context
- **Take your time** - statistical concepts require reflection

## 🤝 Contributing

This is an educational tool. Feel free to:
- Suggest improvements
- Report bugs
- Add more visualizations
- Enhance explanations

## 📚 Additional Resources

- [Statistical Power Analysis for the Behavioral Sciences](https://www.routledge.com/Statistical-Power-Analysis-for-the-Behavioral-Sciences/Cohen/p/book/9780805802832) by Jacob Cohen
- [The ASA Statement on P-Values](https://www.amstat.org/asa/files/pdfs/P-ValueStatement.pdf)
- [Modern Statistics for Modern Biology](https://www.huber.embl.de/msmb/)

## ⚠️ Important Notes

- This tool is for **educational purposes**
- Always consult a statistician for critical research decisions
- **Statistical significance ≠ Practical significance**
- Check your assumptions before applying any test
- Report effect sizes along with p-values

## 📄 License

Educational use. Free to use and modify.

---

**Remember**: Good statistical practice requires understanding, not just following procedures. Use this tool to build intuition and understanding of hypothesis testing! 🎓📊

