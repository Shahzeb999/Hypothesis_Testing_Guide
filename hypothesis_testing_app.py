import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

# Page configuration
st.set_page_config(
    page_title="Interactive Hypothesis Testing Guide",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .section-header {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 1rem;
        border-radius: 8px;
        color: white;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    .info-box {
        background-color: #e7f3ff;
        padding: 1rem;
        border-left: 4px solid #2196F3;
        border-radius: 4px;
        margin: 1rem 0;
    }
    .warning-box {
        background-color: #fff3cd;
        padding: 1rem;
        border-left: 4px solid #ffc107;
        border-radius: 4px;
        margin: 1rem 0;
    }
    .success-box {
        background-color: #d4edda;
        padding: 1rem;
        border-left: 4px solid #28a745;
        border-radius: 4px;
        margin: 1rem 0;
    }
    .beginner-box {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-left: 5px solid #667eea;
        border-radius: 8px;
        margin: 1.5rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .definition-box {
        background-color: #fff9e6;
        padding: 1rem;
        border: 2px solid #ffcc00;
        border-radius: 6px;
        margin: 1rem 0;
    }
    .example-box {
        background-color: #e8f5e9;
        padding: 1rem;
        border-left: 4px solid #4caf50;
        border-radius: 4px;
        margin: 1rem 0;
    }
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.5rem 1rem;
        border-radius: 5px;
        font-weight: bold;
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
</style>
""", unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.title("📚 Navigation")
page = st.sidebar.radio(
    "Select Section:",
    [
        "🏠 Home",
        "🎓 Beginner's Guide",
        "📊 Basics & Distributions",
        "⚠️ Errors & Power",
        "🧪 Statistical Tests",
        "📈 Effect Size & Sample Size",
        "🔍 Advanced Concepts",
        "🎯 Test Selection Tool"
    ]
)

# Helper functions for visualizations
def plot_normal_with_critical_regions(alpha=0.05, test_type='two-tailed'):
    """Plot normal distribution with critical regions"""
    x = np.linspace(-4, 4, 1000)
    y = stats.norm.pdf(x, 0, 1)
    
    fig = go.Figure()
    
    # Main distribution
    fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name='Null Distribution',
                            line=dict(color='blue', width=2)))
    
    if test_type == 'two-tailed':
        critical_low = stats.norm.ppf(alpha/2)
        critical_high = stats.norm.ppf(1 - alpha/2)
        
        # Left rejection region
        x_left = x[x <= critical_low]
        y_left = stats.norm.pdf(x_left, 0, 1)
        fig.add_trace(go.Scatter(x=x_left, y=y_left, fill='tozeroy', 
                                fillcolor='rgba(255, 0, 0, 0.3)',
                                line=dict(color='red'), name='Rejection Region'))
        
        # Right rejection region
        x_right = x[x >= critical_high]
        y_right = stats.norm.pdf(x_right, 0, 1)
        fig.add_trace(go.Scatter(x=x_right, y=y_right, fill='tozeroy',
                                fillcolor='rgba(255, 0, 0, 0.3)',
                                line=dict(color='red'), showlegend=False))
        
    elif test_type == 'right-tailed':
        critical = stats.norm.ppf(1 - alpha)
        x_right = x[x >= critical]
        y_right = stats.norm.pdf(x_right, 0, 1)
        fig.add_trace(go.Scatter(x=x_right, y=y_right, fill='tozeroy',
                                fillcolor='rgba(255, 0, 0, 0.3)',
                                line=dict(color='red'), name='Rejection Region'))
    
    else:  # left-tailed
        critical = stats.norm.ppf(alpha)
        x_left = x[x <= critical]
        y_left = stats.norm.pdf(x_left, 0, 1)
        fig.add_trace(go.Scatter(x=x_left, y=y_left, fill='tozeroy',
                                fillcolor='rgba(255, 0, 0, 0.3)',
                                line=dict(color='red'), name='Rejection Region'))
    
    fig.update_layout(
        title=f'{test_type.title()} Test (α = {alpha})',
        xaxis_title='Z-score',
        yaxis_title='Probability Density',
        height=400,
        showlegend=True
    )
    
    return fig

def plot_type_i_and_ii_errors(effect_size=1.5, alpha=0.05):
    """Visualize Type I and Type II errors"""
    x = np.linspace(-4, 6, 1000)
    
    # Null distribution (H0 is true)
    y_null = stats.norm.pdf(x, 0, 1)
    
    # Alternative distribution (H1 is true)
    y_alt = stats.norm.pdf(x, effect_size, 1)
    
    critical_value = stats.norm.ppf(1 - alpha)
    
    fig = go.Figure()
    
    # Null distribution
    fig.add_trace(go.Scatter(x=x, y=y_null, mode='lines', 
                            name='H₀ Distribution (null)',
                            line=dict(color='blue', width=2)))
    
    # Alternative distribution
    fig.add_trace(go.Scatter(x=x, y=y_alt, mode='lines',
                            name='H₁ Distribution (alternative)',
                            line=dict(color='green', width=2)))
    
    # Type I Error (α)
    x_alpha = x[x >= critical_value]
    y_alpha = stats.norm.pdf(x_alpha, 0, 1)
    fig.add_trace(go.Scatter(x=x_alpha, y=y_alpha, fill='tozeroy',
                            fillcolor='rgba(255, 0, 0, 0.3)',
                            line=dict(color='red', width=0),
                            name=f'Type I Error (α = {alpha})'))
    
    # Type II Error (β)
    x_beta = x[x <= critical_value]
    y_beta = stats.norm.pdf(x_beta, effect_size, 1)
    beta = stats.norm.cdf(critical_value, effect_size, 1)
    fig.add_trace(go.Scatter(x=x_beta, y=y_beta, fill='tozeroy',
                            fillcolor='rgba(255, 165, 0, 0.3)',
                            line=dict(color='orange', width=0),
                            name=f'Type II Error (β = {beta:.3f})'))
    
    # Power (1 - β)
    x_power = x[x >= critical_value]
    y_power = stats.norm.pdf(x_power, effect_size, 1)
    power = 1 - beta
    fig.add_trace(go.Scatter(x=x_power, y=y_power, fill='tozeroy',
                            fillcolor='rgba(0, 255, 0, 0.3)',
                            line=dict(color='lightgreen', width=0),
                            name=f'Power (1-β = {power:.3f})'))
    
    # Critical value line
    fig.add_vline(x=critical_value, line_dash="dash", line_color="black",
                 annotation_text=f"Critical Value = {critical_value:.2f}")
    
    fig.update_layout(
        title='Type I Error, Type II Error, and Statistical Power',
        xaxis_title='Test Statistic',
        yaxis_title='Probability Density',
        height=500,
        showlegend=True
    )
    
    return fig, power, beta

def plot_pvalue_interpretation(test_statistic=2.5):
    """Demonstrate p-value interpretation"""
    x = np.linspace(-4, 4, 1000)
    y = stats.norm.pdf(x, 0, 1)
    
    # Calculate p-value (two-tailed)
    p_value = 2 * (1 - stats.norm.cdf(abs(test_statistic)))
    
    fig = go.Figure()
    
    # Main distribution
    fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name='Null Distribution',
                            line=dict(color='blue', width=2)))
    
    # P-value regions
    x_left = x[x <= -abs(test_statistic)]
    y_left = stats.norm.pdf(x_left, 0, 1)
    fig.add_trace(go.Scatter(x=x_left, y=y_left, fill='tozeroy',
                            fillcolor='rgba(255, 0, 0, 0.4)',
                            line=dict(color='red', width=0),
                            name=f'P-value = {p_value:.4f}'))
    
    x_right = x[x >= abs(test_statistic)]
    y_right = stats.norm.pdf(x_right, 0, 1)
    fig.add_trace(go.Scatter(x=x_right, y=y_right, fill='tozeroy',
                            fillcolor='rgba(255, 0, 0, 0.4)',
                            line=dict(color='red', width=0),
                            showlegend=False))
    
    # Test statistic lines
    fig.add_vline(x=test_statistic, line_dash="dash", line_color="black",
                 annotation_text=f"Observed: {test_statistic:.2f}")
    fig.add_vline(x=-test_statistic, line_dash="dash", line_color="black",
                 annotation_text=f"Observed: {-test_statistic:.2f}")
    
    fig.update_layout(
        title=f'P-value Interpretation (Test Statistic = {test_statistic:.2f})',
        xaxis_title='Z-score',
        yaxis_title='Probability Density',
        height=400
    )
    
    return fig, p_value

def plot_effect_size_impact():
    """Show how sample size affects significance"""
    effect_sizes = [0.2, 0.5, 0.8]  # Small, medium, large
    sample_sizes = np.arange(10, 201, 10)
    
    fig = go.Figure()
    
    for es in effect_sizes:
        powers = []
        for n in sample_sizes:
            # Calculate power for given effect size and sample size
            noncentrality = es * np.sqrt(n)
            critical_value = stats.norm.ppf(0.975)  # Two-tailed, α=0.05
            power = 1 - stats.norm.cdf(critical_value - noncentrality)
            powers.append(power)
        
        fig.add_trace(go.Scatter(x=sample_sizes, y=powers, mode='lines+markers',
                                name=f"Effect Size = {es} ({'Small' if es==0.2 else 'Medium' if es==0.5 else 'Large'})"))
    
    fig.add_hline(y=0.8, line_dash="dash", line_color="red",
                 annotation_text="80% Power (Typical Target)")
    
    fig.update_layout(
        title='Statistical Power vs Sample Size for Different Effect Sizes',
        xaxis_title='Sample Size',
        yaxis_title='Statistical Power (1 - β)',
        height=500,
        hovermode='x unified'
    )
    
    return fig

def plot_cohens_d():
    """Visualize Cohen's d effect sizes"""
    x = np.linspace(-4, 6, 1000)
    
    fig = go.Figure()
    
    # Control group (mean = 0)
    y_control = stats.norm.pdf(x, 0, 1)
    fig.add_trace(go.Scatter(x=x, y=y_control, mode='lines',
                            name='Control Group',
                            line=dict(color='blue', width=2)))
    
    # Different effect sizes
    effect_sizes = {'Small (d=0.2)': 0.2, 'Medium (d=0.5)': 0.5, 'Large (d=0.8)': 0.8}
    colors = ['green', 'orange', 'red']
    
    for (label, d), color in zip(effect_sizes.items(), colors):
        y_treatment = stats.norm.pdf(x, d, 1)
        fig.add_trace(go.Scatter(x=x, y=y_treatment, mode='lines',
                                name=f'Treatment - {label}',
                                line=dict(color=color, width=2, dash='dash')))
    
    fig.update_layout(
        title="Cohen's d Effect Size Visualization",
        xaxis_title='Standardized Score',
        yaxis_title='Probability Density',
        height=500,
        showlegend=True
    )
    
    return fig

def plot_test_usage_frequency():
    """Bar chart of common statistical tests"""
    tests = ['t-test', 'Chi-Square', 'ANOVA', 'Mann-Whitney', 
             'Correlation', 'Regression', 'Wilcoxon', 'Kruskal-Wallis']
    usage = [85, 70, 65, 45, 80, 75, 35, 30]
    
    fig = go.Figure(data=[
        go.Bar(x=tests, y=usage, marker_color=['#667eea', '#764ba2', '#f093fb', 
                                                '#f5576c', '#4facfe', '#00f2fe',
                                                '#43e97b', '#38f9d7'])
    ])
    
    fig.update_layout(
        title='Most Commonly Used Statistical Tests (Usage Frequency %)',
        xaxis_title='Statistical Test',
        yaxis_title='Usage Frequency (%)',
        height=400
    )
    
    return fig

def plot_normality_examples():
    """Show different distribution shapes"""
    np.random.seed(42)
    
    # Generate data
    normal_data = np.random.normal(0, 1, 1000)
    skewed_data = np.random.exponential(2, 1000)
    bimodal_data = np.concatenate([np.random.normal(-2, 0.5, 500),
                                   np.random.normal(2, 0.5, 500)])
    
    fig = make_subplots(rows=1, cols=3,
                        subplot_titles=('Normal Distribution', 
                                       'Right-Skewed Distribution',
                                       'Bimodal Distribution'))
    
    # Normal
    fig.add_trace(go.Histogram(x=normal_data, nbinsx=30, name='Normal',
                              marker_color='#667eea', showlegend=False),
                 row=1, col=1)
    
    # Skewed
    fig.add_trace(go.Histogram(x=skewed_data, nbinsx=30, name='Skewed',
                              marker_color='#f5576c', showlegend=False),
                 row=1, col=2)
    
    # Bimodal
    fig.add_trace(go.Histogram(x=bimodal_data, nbinsx=30, name='Bimodal',
                              marker_color='#43e97b', showlegend=False),
                 row=1, col=3)
    
    fig.update_layout(height=400, title_text="Distribution Shapes for Normality Assessment")
    fig.update_xaxes(title_text="Value")
    fig.update_yaxes(title_text="Frequency")
    
    return fig

def plot_qq_plot():
    """Q-Q plot for normality assessment"""
    np.random.seed(42)
    
    normal_data = np.random.normal(0, 1, 200)
    non_normal_data = np.random.exponential(1, 200)
    
    fig = make_subplots(rows=1, cols=2,
                        subplot_titles=('Q-Q Plot: Normal Data',
                                       'Q-Q Plot: Non-Normal Data'))
    
    # Normal data Q-Q plot
    theoretical_quantiles = stats.norm.ppf(np.linspace(0.01, 0.99, len(normal_data)))
    sample_quantiles = np.sort(normal_data)
    
    fig.add_trace(go.Scatter(x=theoretical_quantiles, y=sample_quantiles,
                            mode='markers', marker=dict(color='blue'),
                            name='Normal Data', showlegend=False),
                 row=1, col=1)
    
    # Reference line
    fig.add_trace(go.Scatter(x=[-3, 3], y=[-3, 3], mode='lines',
                            line=dict(color='red', dash='dash'),
                            name='Reference', showlegend=False),
                 row=1, col=1)
    
    # Non-normal data Q-Q plot
    sample_quantiles_nn = np.sort(non_normal_data)
    theoretical_quantiles_nn = stats.norm.ppf(np.linspace(0.01, 0.99, len(non_normal_data)))
    
    fig.add_trace(go.Scatter(x=theoretical_quantiles_nn, y=sample_quantiles_nn,
                            mode='markers', marker=dict(color='orange'),
                            name='Non-Normal Data', showlegend=False),
                 row=1, col=2)
    
    # Reference line
    fig.add_trace(go.Scatter(x=[-3, 3], y=[-3, 8], mode='lines',
                            line=dict(color='red', dash='dash'),
                            name='Reference', showlegend=False),
                 row=1, col=2)
    
    fig.update_xaxes(title_text="Theoretical Quantiles")
    fig.update_yaxes(title_text="Sample Quantiles")
    fig.update_layout(height=400)
    
    return fig

def plot_multiple_testing_problem():
    """Show growth of Type I error with multiple tests"""
    num_tests = np.arange(1, 51)
    alpha = 0.05
    
    # Probability of at least one Type I error
    family_wise_error = 1 - (1 - alpha) ** num_tests
    
    # Bonferroni correction
    bonferroni_alpha = alpha / num_tests
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(x=num_tests, y=family_wise_error,
                            mode='lines+markers', name='Without Correction',
                            line=dict(color='red', width=2)))
    
    fig.add_hline(y=alpha, line_dash="dash", line_color="blue",
                 annotation_text=f"α = {alpha} (single test)")
    
    fig.update_layout(
        title='Multiple Testing Problem: Growth of Type I Error Rate',
        xaxis_title='Number of Tests Performed',
        yaxis_title='Probability of at Least One Type I Error',
        height=500
    )
    
    return fig

def plot_power_analysis_curves():
    """Power analysis for different effect sizes"""
    sample_sizes = np.arange(10, 301, 5)
    effect_sizes = [0.2, 0.5, 0.8, 1.0]
    
    fig = go.Figure()
    
    for es in effect_sizes:
        powers = []
        for n in sample_sizes:
            # Calculate power for independent samples t-test
            noncentrality = es * np.sqrt(n/2)
            critical_value = stats.t.ppf(0.975, df=2*n-2)
            power = 1 - stats.nct.cdf(critical_value, df=2*n-2, nc=noncentrality)
            powers.append(power)
        
        label = f'd = {es}'
        if es == 0.2:
            label += ' (Small)'
        elif es == 0.5:
            label += ' (Medium)'
        elif es == 0.8:
            label += ' (Large)'
        
        fig.add_trace(go.Scatter(x=sample_sizes, y=powers, mode='lines',
                                name=label, line=dict(width=2)))
    
    fig.add_hline(y=0.8, line_dash="dash", line_color="red",
                 annotation_text="Recommended Power = 0.80")
    
    fig.update_layout(
        title='Power Analysis: Sample Size vs Statistical Power',
        xaxis_title='Sample Size per Group',
        yaxis_title='Statistical Power',
        height=500,
        hovermode='x unified'
    )
    
    return fig

def plot_confidence_intervals():
    """Visualize confidence interval coverage"""
    np.random.seed(42)
    
    true_mean = 100
    std_dev = 15
    n_samples = 30
    n_intervals = 20
    
    fig = go.Figure()
    
    coverage_count = 0
    
    for i in range(n_intervals):
        sample = np.random.normal(true_mean, std_dev, n_samples)
        sample_mean = np.mean(sample)
        se = std_dev / np.sqrt(n_samples)
        ci_lower = sample_mean - 1.96 * se
        ci_upper = sample_mean + 1.96 * se
        
        # Check if CI contains true mean
        contains_true = ci_lower <= true_mean <= ci_upper
        coverage_count += contains_true
        
        color = 'blue' if contains_true else 'red'
        
        fig.add_trace(go.Scatter(
            x=[ci_lower, ci_upper],
            y=[i, i],
            mode='lines+markers',
            line=dict(color=color, width=2),
            marker=dict(size=8),
            name=f'CI {i+1}',
            showlegend=False
        ))
    
    fig.add_vline(x=true_mean, line_dash="dash", line_color="green",
                 line_width=3,
                 annotation_text=f"True Mean = {true_mean}")
    
    fig.update_layout(
        title=f'95% Confidence Intervals (Coverage: {coverage_count}/{n_intervals} = {coverage_count/n_intervals*100:.0f}%)',
        xaxis_title='Value',
        yaxis_title='Sample Number',
        height=600,
        yaxis=dict(autorange='reversed')
    )
    
    return fig

def plot_anova_comparisons():
    """Side-by-side boxplots for ANOVA"""
    np.random.seed(42)
    
    fig = make_subplots(rows=1, cols=2,
                        subplot_titles=('Small Effect (Hard to Detect)',
                                       'Large Effect (Easy to Detect)'))
    
    # Small effect
    group1_small = np.random.normal(100, 15, 50)
    group2_small = np.random.normal(103, 15, 50)
    group3_small = np.random.normal(102, 15, 50)
    
    # Large effect
    group1_large = np.random.normal(100, 15, 50)
    group2_large = np.random.normal(115, 15, 50)
    group3_large = np.random.normal(130, 15, 50)
    
    # Small effect boxplots
    for i, (data, name) in enumerate([(group1_small, 'Group A'),
                                       (group2_small, 'Group B'),
                                       (group3_small, 'Group C')]):
        fig.add_trace(go.Box(y=data, name=name, showlegend=False,
                            marker_color=['#667eea', '#764ba2', '#f093fb'][i]),
                     row=1, col=1)
    
    # Large effect boxplots
    for i, (data, name) in enumerate([(group1_large, 'Group A'),
                                       (group2_large, 'Group B'),
                                       (group3_large, 'Group C')]):
        fig.add_trace(go.Box(y=data, name=name, showlegend=False,
                            marker_color=['#667eea', '#764ba2', '#f093fb'][i]),
                     row=1, col=2)
    
    fig.update_yaxes(title_text="Value")
    fig.update_layout(height=500, title_text="ANOVA: Effect Size Comparison")
    
    return fig

# ============================================================================
# PAGE CONTENT
# ============================================================================

if page == "🏠 Home":
    st.markdown("""
    <div class="main-header">
        <h1>📊 Interactive Guide to Hypothesis Testing</h1>
        <p style="font-size: 1.2rem;">Master statistical inference with interactive visualizations and tools</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="info-box">
            <h3>🎯 What You'll Learn</h3>
            <ul>
                <li>Hypothesis testing fundamentals</li>
                <li>Type I and Type II errors</li>
                <li>Statistical power</li>
                <li>Effect sizes</li>
                <li>Common statistical tests</li>
                <li>Multiple testing corrections</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="success-box">
            <h3>📈 Interactive Features</h3>
            <ul>
                <li>Dynamic visualizations</li>
                <li>Adjustable parameters</li>
                <li>Real-time calculations</li>
                <li>Test selection tool</li>
                <li>Power analysis</li>
                <li>Effect size calculator</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="warning-box">
            <h3>🔍 Key Concepts</h3>
            <ul>
                <li>Null & Alternative hypotheses</li>
                <li>P-values</li>
                <li>Confidence intervals</li>
                <li>Significance levels</li>
                <li>Sample size planning</li>
                <li>Assumptions checking</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
    ## 📚 How to Use This Guide
    
    1. **Navigate** using the sidebar menu on the left
    2. **Explore** each section to understand different concepts
    3. **Interact** with the visualizations by adjusting parameters
    4. **Use** the Test Selection Tool to find the right test for your data
    
    ### Quick Start
    - **Complete beginner?** Start with **🎓 Beginner's Guide** - everything explained in plain English!
    - Some experience? Jump to **📊 Basics & Distributions** for visual examples
    - Need to choose a test? Use **🎯 Test Selection Tool**
    - Planning a study? Check **📈 Effect Size & Sample Size** for sample size calculations
    """)
    
    st.markdown("---")
    
    # Test usage frequency chart on home page
    st.plotly_chart(plot_test_usage_frequency(), use_container_width=True)

elif page == "🎓 Beginner's Guide":
    st.markdown("""
    <div class="section-header">
        <h2>🎓 Beginner's Guide to Hypothesis Testing</h2>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    ## 👋 Welcome! Let's Make Statistics Easy
    
    Don't worry if statistics seems complicated. This guide will break everything down into simple, 
    easy-to-understand concepts with real-world examples. No math degree required!
    """)
    
    st.markdown("---")
    
    st.markdown("""
    <div class="beginner-box">
    <h3>📚 What is Hypothesis Testing? (In Plain English)</h3>
    <p><strong>Imagine you're a detective investigating a claim.</strong></p>
    <p>Someone says: "This new study method helps students score higher on tests."</p>
    <p>Your job is to figure out: <strong>Is this claim true, or just random chance?</strong></p>
    <p>That's exactly what hypothesis testing does! It helps us decide if something is real or just happened by luck.</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("🔑 Key Terms Explained (Like You're 5)")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="definition-box">
        <h4>🎯 Null Hypothesis (H₀)</h4>
        <p><strong>Simple Definition:</strong> "Nothing special is happening"</p>
        <p><strong>Example:</strong> "The new study method doesn't help students score better"</p>
        <p><strong>Think of it as:</strong> The "boring" or "default" answer. We assume this is true until proven otherwise.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="definition-box">
        <h4>📊 P-value</h4>
        <p><strong>Simple Definition:</strong> "How weird is my data?"</p>
        <p><strong>Think of it as:</strong> The probability of getting your results just by random chance</p>
        <p><strong>Low p-value (< 0.05):</strong> "This is too weird to be just chance. Something real is happening!"</p>
        <p><strong>High p-value (≥ 0.05):</strong> "Meh, this could easily happen by luck"</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="definition-box">
        <h4>🎲 Statistical Significance</h4>
        <p><strong>Simple Definition:</strong> "Probably not just luck!"</p>
        <p><strong>Think of it as:</strong> When your result is unusual enough that we believe something real is happening</p>
        <p><strong>Standard:</strong> p-value less than 0.05 (5% chance it's just luck)</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="definition-box">
        <h4>🚀 Alternative Hypothesis (H₁)</h4>
        <p><strong>Simple Definition:</strong> "Something interesting IS happening"</p>
        <p><strong>Example:</strong> "The new study method DOES help students score better"</p>
        <p><strong>Think of it as:</strong> What you're trying to prove. The "exciting" answer.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="definition-box">
        <h4>⚡ Statistical Power</h4>
        <p><strong>Simple Definition:</strong> "How good are you at finding what's there?"</p>
        <p><strong>Think of it as:</strong> Your ability to spot a real effect when it exists</p>
        <p><strong>Like:</strong> A metal detector's ability to find buried treasure. Better power = more likely to find what you're looking for!</p>
        <p><strong>Standard:</strong> We want at least 80% power</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="definition-box">
        <h4>📏 Effect Size</h4>
        <p><strong>Simple Definition:</strong> "How BIG is the difference?"</p>
        <p><strong>Think of it as:</strong> Not just IF there's a difference, but HOW MUCH of a difference</p>
        <p><strong>Example:</strong> Medicine A reduces fever by 0.1°F (tiny), Medicine B reduces by 3°F (big!)</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("📖 A Complete Example Story")
    
    st.markdown("""
    <div class="example-box">
    <h4>🍕 Example: Does Pineapple on Pizza Affect Customer Satisfaction?</h4>
    
    <p><strong>The Situation:</strong> A pizza restaurant owner wants to know if adding pineapple as a topping 
    option increases customer satisfaction scores.</p>
    
    <p><strong>Step 1: State Your Hypotheses</strong></p>
    <ul>
        <li><strong>H₀ (Null):</strong> "Pineapple doesn't change satisfaction" (average satisfaction stays the same)</li>
        <li><strong>H₁ (Alternative):</strong> "Pineapple DOES change satisfaction" (average satisfaction changes)</li>
    </ul>
    
    <p><strong>Step 2: Collect Data</strong></p>
    <ul>
        <li>Before pineapple: Average satisfaction = 7.2 out of 10</li>
        <li>After pineapple: Average satisfaction = 7.8 out of 10</li>
        <li>Difference: 0.6 points higher!</li>
    </ul>
    
    <p><strong>Step 3: Calculate P-value</strong></p>
    <p>The computer calculates: <strong>p-value = 0.03</strong></p>
    
    <p><strong>Step 4: Make a Decision</strong></p>
    <ul>
        <li>P-value (0.03) is less than 0.05 ✅</li>
        <li><strong>Conclusion:</strong> "This difference is statistically significant! Pineapple likely DOES affect satisfaction"</li>
        <li>We <strong>reject the null hypothesis</strong></li>
    </ul>
    
    <p><strong>Step 5: Consider Effect Size</strong></p>
    <ul>
        <li>The difference is 0.6 points on a 10-point scale</li>
        <li>Is this a BIG difference? (Effect size tells us this)</li>
        <li><strong>Important:</strong> Something can be "statistically significant" but still a tiny difference!</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("⚠️ The Two Types of Mistakes You Can Make")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="warning-box">
        <h4>❌ Type I Error (False Alarm)</h4>
        <p><strong>Simple:</strong> You say something is happening when it's really NOT</p>
        <p><strong>Like:</strong> Fire alarm goes off, but there's no fire 🚨</p>
        <p><strong>Also called:</strong> "False Positive"</p>
        <p><strong>Example:</strong> You conclude pineapple improves satisfaction, but it was just random chance</p>
        <p><strong>Probability:</strong> This is your α (alpha), usually set to 0.05 (5%)</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="warning-box">
        <h4>❌ Type II Error (Missed Detection)</h4>
        <p><strong>Simple:</strong> You say nothing is happening when something REALLY IS</p>
        <p><strong>Like:</strong> There's a fire, but the alarm doesn't go off 🔥</p>
        <p><strong>Also called:</strong> "False Negative"</p>
        <p><strong>Example:</strong> You conclude pineapple doesn't help, but it actually does!</p>
        <p><strong>Probability:</strong> This is β (beta). Power = 1 - β</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("🎯 Quick Decision Guide")
    
    st.markdown("""
    <div class="info-box">
    <h4>When you get your results, ask yourself:</h4>
    
    <p><strong>1️⃣ Is my p-value less than 0.05?</strong></p>
    <ul>
        <li><strong>YES:</strong> The result is "statistically significant" - probably not just luck! ✅</li>
        <li><strong>NO:</strong> The result could easily be due to chance - not convincing enough ❌</li>
    </ul>
    
    <p><strong>2️⃣ Is the effect size big enough to matter?</strong></p>
    <ul>
        <li>A 0.1% improvement might be "significant" but is it <strong>meaningful</strong> in real life?</li>
        <li>Always check: Does this difference actually matter practically?</li>
    </ul>
    
    <p><strong>3️⃣ Did I have enough people in my study?</strong></p>
    <ul>
        <li>Small studies might miss real effects (low power)</li>
        <li>Large studies can find tiny, meaningless effects</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("🚀 Your Learning Path")
    
    st.markdown("""
    <div class="success-box">
    <h4>Now that you understand the basics, here's what to explore next:</h4>
    
    <ol>
        <li><strong>📊 Basics & Distributions:</strong> See visual examples of everything we just discussed</li>
        <li><strong>⚠️ Errors & Power:</strong> Learn more about Type I, Type II errors, and statistical power</li>
        <li><strong>🧪 Statistical Tests:</strong> Learn which test to use in different situations</li>
        <li><strong>🎯 Test Selection Tool:</strong> Get personalized recommendations for your data</li>
    </ol>
    
    <p><strong>💡 Pro Tip:</strong> Use the interactive sliders and visualizations in each section. 
    Playing with the numbers is the best way to build intuition!</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("❓ Common Questions from Beginners")
    
    with st.expander("❓ Why do we use 0.05 as the cutoff for p-values?"):
        st.markdown("""
        **Short answer:** It's a tradition that stuck around!
        
        **Longer answer:** It means we're okay with being wrong about 5% of the time (1 in 20 tests). 
        This seems like a reasonable balance. You could use 0.01 (be more careful, fewer false alarms) 
        or 0.10 (be more relaxed, catch more real effects but with more false alarms).
        
        The key is to **decide before you see your data**, not after!
        """)
    
    with st.expander("❓ What if my p-value is 0.051? (Just barely above 0.05)"):
        st.markdown("""
        Don't obsess over arbitrary cutoffs! P-values are continuous, not magical thresholds.
        
        - **p = 0.051** and **p = 0.049** are practically the same
        - Report the exact p-value and let others decide
        - Focus on effect size and confidence intervals too
        - Consider: "How important is this finding in the real world?"
        """)
    
    with st.expander("❓ Can I trust a study with p = 0.04?"):
        st.markdown("""
        **Yes, but...** also check:
        
        1. **Sample size:** Was the study big enough?
        2. **Effect size:** Is the difference actually meaningful?
        3. **Study design:** Was it well-designed?
        4. **Replication:** Have others found similar results?
        5. **Pre-registration:** Did they decide their analysis plan beforehand?
        
        A p-value is just one piece of evidence, not the whole story!
        """)
    
    with st.expander("❓ What's the difference between 'significant' and 'important'?"):
        st.markdown("""
        **Great question!** This confuses even experts.
        
        **Statistically Significant** = Probably not due to chance (p < 0.05)
        
        **Practically Important** = Big enough to matter in real life
        
        **Example:**
        - A new medicine reduces cold duration by 0.5 hours (p = 0.001)
        - This is **statistically significant** (very unlikely due to chance)
        - But is half an hour really **important**? Maybe not worth the cost!
        
        **Always ask both questions!**
        """)
    
    with st.expander("❓ How many people do I need for my study?"):
        st.markdown("""
        It depends on:
        
        1. **How big is the effect you're looking for?**
           - Big effects: Need fewer people
           - Small effects: Need more people
        
        2. **How much power do you want?**
           - Usually we want 80% power (80% chance of finding the effect if it's real)
        
        3. **How careful do you want to be?**
           - Lower α (like 0.01) requires more people
        
        **Use the Sample Size Calculator** in the "📈 Effect Size & Sample Size" section!
        
        **Rule of thumb:** Most psychology/social science studies need at least 50-100 people per group.
        """)

elif page == "📊 Basics & Distributions":
    st.markdown("""
    <div class="section-header">
        <h2>📊 Hypothesis Testing Basics & Distributions</h2>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    ## What is Hypothesis Testing?
    
    Hypothesis testing is a statistical method for making decisions about population parameters 
    based on sample data. It involves:
    
    1. **Null Hypothesis (H₀)**: The default assumption (e.g., "no effect" or "no difference")
    2. **Alternative Hypothesis (H₁)**: What we're trying to prove (e.g., "there is an effect")
    3. **Test Statistic**: A value calculated from sample data
    4. **P-value**: Probability of observing our data if H₀ is true
    5. **Decision**: Reject H₀ if p-value < α (significance level)
    """)
    
    st.markdown("---")
    
    st.subheader("🎯 Normal Distribution with Critical Regions")
    
    col1, col2 = st.columns([1, 3])
    
    with col1:
        alpha = st.slider("Significance Level (α)", 0.01, 0.10, 0.05, 0.01)
        test_type = st.selectbox("Test Type", 
                                 ['two-tailed', 'right-tailed', 'left-tailed'])
    
    with col2:
        fig = plot_normal_with_critical_regions(alpha, test_type)
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("""
    <div class="info-box">
    <strong>Interpretation:</strong> The red shaded areas represent the rejection regions. 
    If your test statistic falls in these regions, you reject the null hypothesis.
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("📉 P-value Interpretation")
    
    col1, col2 = st.columns([1, 3])
    
    with col1:
        test_stat = st.slider("Test Statistic", -4.0, 4.0, 2.5, 0.1)
    
    with col2:
        fig, p_val = plot_pvalue_interpretation(test_stat)
        st.plotly_chart(fig, use_container_width=True)
    
    if p_val < 0.05:
        st.markdown(f"""
        <div class="success-box">
        <strong>P-value = {p_val:.4f}</strong><br>
        This is less than 0.05, so we would <strong>reject the null hypothesis</strong> at the 5% significance level.
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="warning-box">
        <strong>P-value = {p_val:.4f}</strong><br>
        This is greater than 0.05, so we would <strong>fail to reject the null hypothesis</strong> at the 5% significance level.
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("📊 Distribution Shapes & Normality")
    
    st.plotly_chart(plot_normality_examples(), use_container_width=True)
    
    st.markdown("""
    <div class="info-box">
    Many statistical tests assume normality. Always check your data distribution before choosing a test:
    <ul>
        <li><strong>Normal:</strong> Use parametric tests (t-test, ANOVA)</li>
        <li><strong>Skewed/Non-normal:</strong> Consider non-parametric tests (Mann-Whitney, Wilcoxon)</li>
        <li><strong>Bimodal:</strong> May indicate two distinct populations</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("📈 Q-Q Plots for Normality Assessment")
    
    st.plotly_chart(plot_qq_plot(), use_container_width=True)
    
    st.markdown("""
    <div class="info-box">
    <strong>How to read Q-Q plots:</strong>
    <ul>
        <li>Points following the diagonal line → data is approximately normal</li>
        <li>Points deviating from the line → data is non-normal</li>
        <li>S-shaped curve → heavy or light tails</li>
        <li>Points above/below line → skewness</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

elif page == "⚠️ Errors & Power":
    st.markdown("""
    <div class="section-header">
        <h2>⚠️ Type I & Type II Errors and Statistical Power</h2>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="beginner-box">
    <h3>🤔 What Are These Errors?</h3>
    <p><strong>Think of it like a medical test:</strong></p>
    <ul>
        <li><strong>Type I Error:</strong> Test says you're sick, but you're actually healthy (False Alarm 🚨)</li>
        <li><strong>Type II Error:</strong> Test says you're healthy, but you're actually sick (Missed Detection 😴)</li>
        <li><strong>Power:</strong> How good the test is at catching sick people (Detection Ability 💪)</li>
    </ul>
    <p>We can't avoid both errors completely - there's always a trade-off!</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    ## Understanding Errors in Hypothesis Testing
    
    | Reality / Decision | Don't Reject H₀ | Reject H₀ |
    |-------------------|-----------------|-----------|
    | **H₀ is True** | ✅ Correct Decision | ❌ **Type I Error (α)** |
    | **H₁ is True** | ❌ **Type II Error (β)** | ✅ Correct Decision **(Power = 1-β)** |
    
    - **Type I Error (α)**: False Positive - Rejecting H₀ when it's actually true
    - **Type II Error (β)**: False Negative - Failing to reject H₀ when H₁ is true
    - **Statistical Power (1-β)**: Probability of correctly rejecting H₀ when H₁ is true
    """)
    
    st.markdown("""
    <div class="example-box">
    <h4>🔍 Real-World Example: Drug Testing</h4>
    <p><strong>Scenario:</strong> Testing if a new drug lowers blood pressure</p>
    <ul>
        <li><strong>H₀:</strong> "The drug doesn't work" (no effect)</li>
        <li><strong>H₁:</strong> "The drug works" (lowers blood pressure)</li>
    </ul>
    <p><strong>Type I Error (α = 5%):</strong></p>
    <ul>
        <li>We conclude the drug works, but it really doesn't</li>
        <li>We might give people an ineffective (and expensive!) drug</li>
        <li>Happens 5% of the time even when we're careful</li>
    </ul>
    <p><strong>Type II Error (β):</strong></p>
    <ul>
        <li>We conclude the drug doesn't work, but it actually does</li>
        <li>We throw away a good drug that could help people!</li>
        <li>More likely when: small sample size, small effect, or noisy data</li>
    </ul>
    <p><strong>Power (1-β = 80%):</strong></p>
    <ul>
        <li>If the drug works, we have an 80% chance of detecting it</li>
        <li>Higher power = better chance of finding real effects</li>
        <li>Increase power by: larger sample, bigger effect, or less noise</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("🎯 Interactive Type I & Type II Error Visualization")
    
    col1, col2 = st.columns([1, 3])
    
    with col1:
        effect_size = st.slider("Effect Size (distance between means)", 
                                0.5, 3.0, 1.5, 0.1)
        alpha_error = st.slider("Significance Level (α)", 
                               0.01, 0.10, 0.05, 0.01)
    
    with col2:
        fig, power, beta = plot_type_i_and_ii_errors(effect_size, alpha_error)
        st.plotly_chart(fig, use_container_width=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
        <div class="warning-box">
        <h4>Type I Error (α)</h4>
        <h2>{alpha_error:.3f}</h2>
        <p>Probability of false positive</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="warning-box">
        <h4>Type II Error (β)</h4>
        <h2>{beta:.3f}</h2>
        <p>Probability of false negative</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="success-box">
        <h4>Statistical Power (1-β)</h4>
        <h2>{power:.3f}</h2>
        <p>Probability of detecting effect</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Explanation of what these numbers mean
    st.markdown("""
    <div class="beginner-box">
    <h4>🤓 What Do These Numbers Mean?</h4>
    """, unsafe_allow_html=True)
    
    st.markdown(f"""
    **Type I Error (α = {alpha_error}):** Out of 100 studies where there's NO real effect, 
    about **{int(alpha_error*100)}** will incorrectly say there IS an effect. This is your "false alarm" rate.
    
    **Type II Error (β = {beta:.3f}):** Out of 100 studies where there IS a real effect, 
    about **{int(beta*100)}** will miss it and incorrectly say there's NO effect. This is your "miss" rate.
    
    **Power = {power:.3f} ({power*100:.1f}%):** If there's a real effect of this size, you have a 
    **{power*100:.1f}%** chance of detecting it. 
    """)
    
    if power < 0.8:
        st.markdown(f"""
        <div style="background-color: #fff3cd; padding: 1rem; border-radius: 6px; margin: 1rem 0;">
        <strong>⚠️ Your Power is Only {power*100:.1f}%!</strong>
        <p>This means if there's a real effect, you'll only find it about **{int(power*100)}** times out of 100.</p>
        <p><strong>That's like playing a game where you win only {int(power*100)}% of the time - not great odds!</strong></p>
        <p><strong>To improve:</strong></p>
        <ul>
            <li>🔼 <strong>Increase Effect Size slider</strong> → If the effect is bigger, it's easier to spot</li>
            <li>📊 <strong>Get more participants</strong> → Larger samples give clearer signals</li>
            <li>📉 <strong>Reduce noise in measurements</strong> → More precise measurements help</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div style="background-color: #d4edda; padding: 1rem; border-radius: 6px; margin: 1rem 0;">
        <strong>✅ Good Power! ({power*100:.1f}%)</strong>
        <p>You have a strong chance of detecting the effect if it's real. Most researchers aim for 80% power, and you're there!</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("📈 Power Analysis: Sample Size vs Power")
    
    st.plotly_chart(plot_power_analysis_curves(), use_container_width=True)
    
    st.markdown("""
    <div class="info-box">
    <h4>Key Insights:</h4>
    <ul>
        <li>Larger effect sizes require smaller sample sizes to achieve adequate power</li>
        <li>Small effects need large samples (often 100+ per group) for 80% power</li>
        <li>Power increases with sample size, but with diminishing returns</li>
        <li>Always conduct power analysis <strong>before</strong> collecting data</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("🎲 Effect of Sample Size on Significance")
    
    st.plotly_chart(plot_effect_size_impact(), use_container_width=True)
    
    st.markdown("""
    <div class="warning-box">
    <strong>Important:</strong> With large enough sample sizes, even tiny effects become "statistically significant." 
    This is why <strong>effect sizes</strong> matter just as much as p-values!
    </div>
    """, unsafe_allow_html=True)

elif page == "🧪 Statistical Tests":
    st.markdown("""
    <div class="section-header">
        <h2>🧪 Common Statistical Tests</h2>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    ## Choosing the Right Test
    
    The choice of statistical test depends on:
    1. **Type of data** (continuous, ordinal, categorical)
    2. **Number of groups** being compared
    3. **Data distribution** (normal vs. non-normal)
    4. **Independence** of observations
    5. **Type of research question**
    """)
    
    st.markdown("---")
    
    # Test comparison table
    st.subheader("📋 Statistical Tests Quick Reference")
    
    test_data = {
        'Test': ['Independent t-test', 'Paired t-test', 'One-way ANOVA', 
                'Chi-Square', 'Mann-Whitney U', 'Wilcoxon Signed-Rank',
                'Kruskal-Wallis', 'Pearson Correlation', 'Spearman Correlation'],
        'Use Case': [
            'Compare means of 2 independent groups',
            'Compare means of 2 related groups',
            'Compare means of 3+ independent groups',
            'Test association between categorical variables',
            'Non-parametric alternative to t-test',
            'Non-parametric alternative to paired t-test',
            'Non-parametric alternative to ANOVA',
            'Measure linear relationship (normal data)',
            'Measure monotonic relationship (any data)'
        ],
        'Data Type': [
            'Continuous', 'Continuous', 'Continuous',
            'Categorical', 'Ordinal/Continuous', 'Ordinal/Continuous',
            'Ordinal/Continuous', 'Continuous', 'Ordinal/Continuous'
        ],
        'Assumptions': [
            'Normality, equal variances',
            'Normality of differences',
            'Normality, equal variances',
            'Expected frequency ≥ 5',
            'Independent observations',
            'Symmetric differences',
            'Independent observations',
            'Linearity, normality',
            'Monotonic relationship'
        ]
    }
    
    df = pd.DataFrame(test_data)
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    st.markdown("---")
    
    st.subheader("📊 ANOVA Visual Comparison")
    
    st.plotly_chart(plot_anova_comparisons(), use_container_width=True)
    
    st.markdown("""
    <div class="info-box">
    <strong>ANOVA (Analysis of Variance)</strong> tests whether means differ across 3+ groups:
    <ul>
        <li><strong>Left plot:</strong> Small effect - groups overlap considerably, hard to detect differences</li>
        <li><strong>Right plot:</strong> Large effect - clear separation between groups, easy to detect</li>
        <li>F-statistic measures ratio of between-group to within-group variance</li>
        <li>Post-hoc tests (Tukey, Bonferroni) identify which specific groups differ</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("🎯 Example: Independent Samples t-test")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Group A")
        mean_a = st.number_input("Mean", value=100.0, key="mean_a")
        std_a = st.number_input("Std Dev", value=15.0, key="std_a")
        n_a = st.number_input("Sample Size", value=30, min_value=2, key="n_a")
    
    with col2:
        st.markdown("#### Group B")
        mean_b = st.number_input("Mean", value=110.0, key="mean_b")
        std_b = st.number_input("Std Dev", value=15.0, key="std_b")
        n_b = st.number_input("Sample Size", value=30, min_value=2, key="n_b")
    
    if st.button("Calculate t-test"):
        # Calculate t-statistic
        pooled_std = np.sqrt(((n_a - 1) * std_a**2 + (n_b - 1) * std_b**2) / (n_a + n_b - 2))
        se = pooled_std * np.sqrt(1/n_a + 1/n_b)
        t_stat = (mean_a - mean_b) / se
        df = n_a + n_b - 2
        p_value = 2 * (1 - stats.t.cdf(abs(t_stat), df))
        
        # Cohen's d
        cohens_d = (mean_a - mean_b) / pooled_std
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("t-statistic", f"{t_stat:.3f}")
        with col2:
            st.metric("p-value", f"{p_value:.4f}")
        with col3:
            st.metric("Cohen's d", f"{cohens_d:.3f}")
        with col4:
            st.metric("Degrees of Freedom", df)
        
        if p_value < 0.05:
            st.markdown("""
            <div class="success-box">
            ✅ <strong>Statistically significant difference</strong> (p < 0.05)
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="warning-box">
            ❌ <strong>No statistically significant difference</strong> (p ≥ 0.05)
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("🔢 Confidence Intervals")
    
    st.plotly_chart(plot_confidence_intervals(), use_container_width=True)
    
    st.markdown("""
    <div class="info-box">
    <h4>Understanding Confidence Intervals:</h4>
    <ul>
        <li>95% CI means: if we repeated the study 100 times, about 95 CIs would contain the true parameter</li>
        <li><strong>Blue lines:</strong> CIs that contain the true mean</li>
        <li><strong>Red lines:</strong> CIs that miss the true mean (expected ~5% of the time)</li>
        <li>Wider CIs indicate more uncertainty (smaller samples, higher variability)</li>
        <li>CIs provide more information than p-values alone</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

elif page == "📈 Effect Size & Sample Size":
    st.markdown("""
    <div class="section-header">
        <h2>📈 Effect Size and Sample Size Planning</h2>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    ## Why Effect Size Matters
    
    **Statistical significance ≠ Practical significance**
    
    - **P-value** tells you if an effect exists (probability)
    - **Effect size** tells you how large the effect is (magnitude)
    - With large samples, tiny effects can be "significant" but meaningless
    - Always report both p-values and effect sizes!
    """)
    
    st.markdown("---")
    
    st.subheader("📊 Cohen's d: Standardized Effect Size")
    
    st.plotly_chart(plot_cohens_d(), use_container_width=True)
    
    st.markdown("""
    ### Cohen's d Interpretation
    
    | Effect Size | Cohen's d | Interpretation |
    |------------|-----------|----------------|
    | **Small** | 0.2 | Subtle difference, hard to notice |
    | **Medium** | 0.5 | Moderate difference, noticeable |
    | **Large** | 0.8 | Substantial difference, obvious |
    
    **Formula:** d = (Mean₁ - Mean₂) / Pooled Standard Deviation
    """)
    
    st.markdown("""
    <div class="info-box">
    <strong>Example interpretations:</strong>
    <ul>
        <li>d = 0.2: Average person in treatment group is at 58th percentile of control group</li>
        <li>d = 0.5: Average person in treatment group is at 69th percentile of control group</li>
        <li>d = 0.8: Average person in treatment group is at 79th percentile of control group</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("🔬 Sample Size Calculator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        desired_power = st.slider("Desired Power (1-β)", 0.70, 0.95, 0.80, 0.05)
        alpha_level = st.slider("Significance Level (α)", 0.01, 0.10, 0.05, 0.01)
    
    with col2:
        expected_effect = st.selectbox("Expected Effect Size",
                                       ["Small (d=0.2)", "Medium (d=0.5)", "Large (d=0.8)", "Custom"])
        
        if expected_effect == "Custom":
            effect_size_d = st.number_input("Custom Cohen's d", 0.1, 2.0, 0.5, 0.1)
        else:
            effect_size_d = {"Small (d=0.2)": 0.2, "Medium (d=0.5)": 0.5, "Large (d=0.8)": 0.8}[expected_effect]
    
    # Calculate required sample size (approximation)
    z_alpha = stats.norm.ppf(1 - alpha_level/2)
    z_beta = stats.norm.ppf(desired_power)
    n_per_group = ((z_alpha + z_beta) / effect_size_d) ** 2 * 2
    
    st.markdown(f"""
    <div class="success-box">
    <h3>Required Sample Size per Group: {int(np.ceil(n_per_group))}</h3>
    <p>Total sample size needed: {int(np.ceil(n_per_group * 2))}</p>
    <p>This gives you {desired_power*100:.0f}% power to detect an effect size of {effect_size_d} at α = {alpha_level}</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("⚡ Power vs Sample Size Curves")
    
    st.plotly_chart(plot_power_analysis_curves(), use_container_width=True)
    
    st.markdown("""
    <div class="warning-box">
    <h4>Key Takeaways:</h4>
    <ul>
        <li><strong>Small effects (d=0.2):</strong> Need 300+ per group for 80% power</li>
        <li><strong>Medium effects (d=0.5):</strong> Need ~64 per group for 80% power</li>
        <li><strong>Large effects (d=0.8):</strong> Need ~26 per group for 80% power</li>
        <li>Doubling sample size doesn't double power - returns diminish</li>
        <li>Plan sample size <strong>before</strong> data collection!</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("📐 Effect Size for Different Tests")
    
    effect_size_table = {
        'Test': ['t-test', 'ANOVA', 'Correlation', 'Chi-Square', 'Regression'],
        'Effect Size Measure': ["Cohen's d", 'η² (Eta-squared)', 'r (Pearson)', 'Cramér\'s V', 'R²'],
        'Small': ['0.2', '0.01', '0.1', '0.1', '0.02'],
        'Medium': ['0.5', '0.06', '0.3', '0.3', '0.13'],
        'Large': ['0.8', '0.14', '0.5', '0.5', '0.26']
    }
    
    df_effect = pd.DataFrame(effect_size_table)
    st.dataframe(df_effect, use_container_width=True, hide_index=True)

elif page == "🔍 Advanced Concepts":
    st.markdown("""
    <div class="section-header">
        <h2>🔍 Advanced Concepts in Hypothesis Testing</h2>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("🎲 The Multiple Testing Problem")
    
    st.plotly_chart(plot_multiple_testing_problem(), use_container_width=True)
    
    st.markdown("""
    ### Why Multiple Testing is a Problem
    
    When you perform multiple hypothesis tests, the probability of making at least one Type I error increases dramatically:
    
    - **1 test at α=0.05:** 5% chance of false positive
    - **10 tests:** 40% chance of at least one false positive
    - **20 tests:** 64% chance of at least one false positive
    - **50 tests:** 92% chance of at least one false positive
    
    **Formula:** P(at least one Type I error) = 1 - (1 - α)^n
    """)
    
    st.markdown("""
    <div class="warning-box">
    <h4>⚠️ Common Scenarios:</h4>
    <ul>
        <li>Testing multiple outcomes in clinical trials</li>
        <li>Comparing many groups in ANOVA</li>
        <li>Genome-wide association studies (millions of tests!)</li>
        <li>A/B testing multiple features simultaneously</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("🛡️ Corrections for Multiple Testing")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### Bonferroni Correction
        
        **Most conservative approach**
        
        Adjusted α = α / number of tests
        
        **Example:** For 10 tests at α=0.05:
        - Adjusted α = 0.05 / 10 = 0.005
        
        **Pros:**
        - Simple to calculate
        - Controls family-wise error rate
        
        **Cons:**
        - Very conservative (low power)
        - May miss real effects
        """)
    
    with col2:
        st.markdown("""
        ### Benjamini-Hochberg (FDR)
        
        **Less conservative approach**
        
        Controls False Discovery Rate instead of family-wise error
        
        **Procedure:**
        1. Order p-values from smallest to largest
        2. Find largest p-value where p ≤ (rank/n) × α
        3. Reject that test and all smaller p-values
        
        **Pros:**
        - More powerful than Bonferroni
        - Better for exploratory research
        
        **Cons:**
        - Allows some false positives
        """)
    
    st.markdown("---")
    
    st.subheader("🧮 Multiple Testing Calculator")
    
    num_tests = st.slider("Number of tests being performed", 1, 50, 10)
    original_alpha = st.slider("Original significance level (α)", 0.01, 0.10, 0.05, 0.01)
    
    bonferroni_alpha = original_alpha / num_tests
    family_wise_error = 1 - (1 - original_alpha) ** num_tests
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
        <div class="info-box">
        <h4>Original α</h4>
        <h2>{original_alpha:.4f}</h2>
        <p>Per-test error rate</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="warning-box">
        <h4>Family-wise Error</h4>
        <h2>{family_wise_error:.4f}</h2>
        <p>Overall error rate</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="success-box">
        <h4>Bonferroni α</h4>
        <h2>{bonferroni_alpha:.4f}</h2>
        <p>Corrected threshold</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("🎯 One-tailed vs Two-tailed Tests")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### Two-tailed Test (Default)
        
        **Use when:** Testing for any difference (≠)
        
        **Examples:**
        - Is the new drug different from placebo?
        - Do men and women differ in height?
        
        **Critical regions:** Both tails
        
        **P-value:** Probability in both tails
        
        ✅ **Recommended:** More conservative, standard practice
        """)
    
    with col2:
        st.markdown("""
        ### One-tailed Test
        
        **Use when:** Testing for specific direction (> or <)
        
        **Examples:**
        - Is the new drug better than placebo?
        - Are taller people heavier?
        
        **Critical region:** One tail only
        
        **P-value:** Probability in one tail
        
        ⚠️ **Caution:** Must be justified beforehand
        """)
    
    st.markdown("""
    <div class="warning-box">
    <strong>⚠️ Warning:</strong> Don't choose one-tailed after seeing your data! This is considered p-hacking.
    One-tailed tests should only be used when there's strong theoretical reason to expect an effect in one direction only.
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("📚 Common Mistakes to Avoid")
    
    mistakes = {
        'Mistake': [
            'P-hacking',
            'HARKing',
            'Ignoring effect size',
            'Ignoring assumptions',
            'Confusing significance with importance',
            'Optional stopping',
            'Cherry-picking results'
        ],
        'Description': [
            'Trying multiple analyses until finding p < 0.05',
            'Hypothesizing After Results are Known',
            'Only reporting p-values without effect sizes',
            'Not checking normality, equal variances, etc.',
            'Treating p < 0.05 as "important" regardless of effect size',
            'Stopping data collection when p < 0.05',
            'Only reporting significant results, hiding others'
        ],
        'Solution': [
            'Pre-register analysis plan, correct for multiple testing',
            'Clearly distinguish exploratory from confirmatory',
            'Always report effect sizes and confidence intervals',
            'Check assumptions before testing, use appropriate tests',
            'Evaluate practical significance separately',
            'Determine sample size beforehand',
            'Report all tests performed, not just significant ones'
        ]
    }
    
    df_mistakes = pd.DataFrame(mistakes)
    st.dataframe(df_mistakes, use_container_width=True, hide_index=True)

elif page == "🎯 Test Selection Tool":
    st.markdown("""
    <div class="section-header">
        <h2>🎯 Statistical Test Selection Tool</h2>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    Answer the questions below to get a recommendation for the appropriate statistical test for your data.
    """)
    
    st.markdown("---")
    
    # Question 1: Research Question Type
    st.subheader("1️⃣ What type of research question do you have?")
    
    question_type = st.radio(
        "",
        [
            "Compare groups (means or medians)",
            "Test association/relationship between variables",
            "Predict an outcome from predictors",
            "Test distribution or goodness of fit"
        ]
    )
    
    if question_type == "Compare groups (means or medians)":
        st.subheader("2️⃣ How many groups are you comparing?")
        num_groups = st.radio("", ["2 groups", "3 or more groups"])
        
        st.subheader("3️⃣ Are the groups independent or related?")
        independence = st.radio("", ["Independent (different subjects)", 
                                     "Related/Paired (same subjects, repeated measures)"])
        
        st.subheader("4️⃣ What type of data do you have?")
        data_type = st.radio("", ["Continuous (interval/ratio)", 
                                   "Ordinal (ranked)"])
        
        st.subheader("5️⃣ Is your data normally distributed?")
        normality = st.radio("", ["Yes, approximately normal", 
                                   "No, clearly non-normal",
                                   "Not sure"])
        
        # Recommendation logic
        st.markdown("---")
        st.markdown("## 📋 Recommended Test:")
        
        if num_groups == "2 groups":
            if independence == "Independent (different subjects)":
                if normality == "Yes, approximately normal":
                    st.markdown("""
                    <div class="success-box">
                    <h3>✅ Independent Samples t-test</h3>
                    <p><strong>Purpose:</strong> Compare means of two independent groups</p>
                    <p><strong>Assumptions:</strong></p>
                    <ul>
                        <li>Continuous data</li>
                        <li>Independent observations</li>
                        <li>Approximately normal distribution in each group</li>
                        <li>Equal variances (or use Welch's t-test)</li>
                    </ul>
                    <p><strong>Python/R code:</strong></p>
                    <code>scipy.stats.ttest_ind(group1, group2)</code><br>
                    <code>t.test(group1, group2)</code>
                    <p><strong>Effect size:</strong> Cohen's d</p>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div class="success-box">
                    <h3>✅ Mann-Whitney U Test</h3>
                    <p><strong>Purpose:</strong> Non-parametric alternative to t-test</p>
                    <p><strong>Assumptions:</strong></p>
                    <ul>
                        <li>Ordinal or continuous data</li>
                        <li>Independent observations</li>
                        <li>No assumption of normality</li>
                    </ul>
                    <p><strong>Python/R code:</strong></p>
                    <code>scipy.stats.mannwhitneyu(group1, group2)</code><br>
                    <code>wilcox.test(group1, group2)</code>
                    <p><strong>Effect size:</strong> r = Z / √N</p>
                    </div>
                    """, unsafe_allow_html=True)
            else:  # Related/Paired
                if normality == "Yes, approximately normal":
                    st.markdown("""
                    <div class="success-box">
                    <h3>✅ Paired Samples t-test</h3>
                    <p><strong>Purpose:</strong> Compare means of two related groups</p>
                    <p><strong>Assumptions:</strong></p>
                    <ul>
                        <li>Continuous data</li>
                        <li>Paired observations</li>
                        <li>Differences are approximately normally distributed</li>
                    </ul>
                    <p><strong>Python/R code:</strong></p>
                    <code>scipy.stats.ttest_rel(before, after)</code><br>
                    <code>t.test(before, after, paired=TRUE)</code>
                    <p><strong>Effect size:</strong> Cohen's d</p>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div class="success-box">
                    <h3>✅ Wilcoxon Signed-Rank Test</h3>
                    <p><strong>Purpose:</strong> Non-parametric alternative to paired t-test</p>
                    <p><strong>Assumptions:</strong></p>
                    <ul>
                        <li>Ordinal or continuous data</li>
                        <li>Paired observations</li>
                        <li>Differences are symmetric</li>
                    </ul>
                    <p><strong>Python/R code:</strong></p>
                    <code>scipy.stats.wilcoxon(before, after)</code><br>
                    <code>wilcox.test(before, after, paired=TRUE)</code>
                    <p><strong>Effect size:</strong> r = Z / √N</p>
                    </div>
                    """, unsafe_allow_html=True)
        
        else:  # 3 or more groups
            if independence == "Independent (different subjects)":
                if normality == "Yes, approximately normal":
                    st.markdown("""
                    <div class="success-box">
                    <h3>✅ One-way ANOVA</h3>
                    <p><strong>Purpose:</strong> Compare means of three or more independent groups</p>
                    <p><strong>Assumptions:</strong></p>
                    <ul>
                        <li>Continuous data</li>
                        <li>Independent observations</li>
                        <li>Normal distribution in each group</li>
                        <li>Equal variances across groups</li>
                    </ul>
                    <p><strong>Python/R code:</strong></p>
                    <code>scipy.stats.f_oneway(group1, group2, group3)</code><br>
                    <code>aov(value ~ group, data)</code>
                    <p><strong>Post-hoc tests:</strong> Tukey HSD, Bonferroni</p>
                    <p><strong>Effect size:</strong> η² (eta-squared)</p>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div class="success-box">
                    <h3>✅ Kruskal-Wallis Test</h3>
                    <p><strong>Purpose:</strong> Non-parametric alternative to ANOVA</p>
                    <p><strong>Assumptions:</strong></p>
                    <ul>
                        <li>Ordinal or continuous data</li>
                        <li>Independent observations</li>
                        <li>Similar distribution shapes</li>
                    </ul>
                    <p><strong>Python/R code:</strong></p>
                    <code>scipy.stats.kruskal(group1, group2, group3)</code><br>
                    <code>kruskal.test(value ~ group, data)</code>
                    <p><strong>Post-hoc tests:</strong> Dunn's test</p>
                    <p><strong>Effect size:</strong> ε² (epsilon-squared)</p>
                    </div>
                    """, unsafe_allow_html=True)
            else:  # Related
                if normality == "Yes, approximately normal":
                    st.markdown("""
                    <div class="success-box">
                    <h3>✅ Repeated Measures ANOVA</h3>
                    <p><strong>Purpose:</strong> Compare means across multiple time points/conditions</p>
                    <p><strong>Assumptions:</strong></p>
                    <ul>
                        <li>Continuous data</li>
                        <li>Related observations</li>
                        <li>Normal distribution</li>
                        <li>Sphericity (equal variances of differences)</li>
                    </ul>
                    <p><strong>Python/R code:</strong></p>
                    <code>pingouin.rm_anova(data, dv='score', within='time', subject='id')</code><br>
                    <code>aov(score ~ time + Error(subject/time), data)</code>
                    <p><strong>Effect size:</strong> partial η²</p>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div class="success-box">
                    <h3>✅ Friedman Test</h3>
                    <p><strong>Purpose:</strong> Non-parametric alternative to repeated measures ANOVA</p>
                    <p><strong>Assumptions:</strong></p>
                    <ul>
                        <li>Ordinal or continuous data</li>
                        <li>Related observations</li>
                        <li>No assumption of normality</li>
                    </ul>
                    <p><strong>Python/R code:</strong></p>
                    <code>scipy.stats.friedmanchisquare(time1, time2, time3)</code><br>
                    <code>friedman.test(score ~ time | subject, data)</code>
                    <p><strong>Post-hoc tests:</strong> Nemenyi test</p>
                    </div>
                    """, unsafe_allow_html=True)
    
    elif question_type == "Test association/relationship between variables":
        st.subheader("2️⃣ What types of variables do you have?")
        var_types = st.radio("",
                            ["Both continuous",
                             "Both categorical",
                             "One continuous, one categorical"])
        
        if var_types == "Both continuous":
            st.subheader("3️⃣ Do you expect a linear relationship?")
            linearity = st.radio("", ["Yes, linear", "Maybe non-linear/monotonic"])
            
            st.markdown("---")
            st.markdown("## 📋 Recommended Test:")
            
            if linearity == "Yes, linear":
                st.markdown("""
                <div class="success-box">
                <h3>✅ Pearson Correlation</h3>
                <p><strong>Purpose:</strong> Measure linear relationship between two continuous variables</p>
                <p><strong>Assumptions:</strong></p>
                <ul>
                    <li>Both variables continuous</li>
                    <li>Linear relationship</li>
                    <li>Bivariate normality</li>
                    <li>No outliers</li>
                </ul>
                <p><strong>Python/R code:</strong></p>
                <code>scipy.stats.pearsonr(x, y)</code><br>
                <code>cor.test(x, y, method="pearson")</code>
                <p><strong>Interpretation:</strong> r ranges from -1 to +1</p>
                <p><strong>Effect size:</strong> r itself (0.1=small, 0.3=medium, 0.5=large)</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="success-box">
                <h3>✅ Spearman Correlation</h3>
                <p><strong>Purpose:</strong> Measure monotonic relationship (not necessarily linear)</p>
                <p><strong>Assumptions:</strong></p>
                <ul>
                    <li>Both variables ordinal or continuous</li>
                    <li>Monotonic relationship (one increases, other increases or decreases)</li>
                    <li>No assumption of normality or linearity</li>
                </ul>
                <p><strong>Python/R code:</strong></p>
                <code>scipy.stats.spearmanr(x, y)</code><br>
                <code>cor.test(x, y, method="spearman")</code>
                <p><strong>Interpretation:</strong> ρ (rho) ranges from -1 to +1</p>
                </div>
                """, unsafe_allow_html=True)
        
        elif var_types == "Both categorical":
            st.markdown("---")
            st.markdown("## 📋 Recommended Test:")
            
            st.markdown("""
            <div class="success-box">
            <h3>✅ Chi-Square Test of Independence</h3>
            <p><strong>Purpose:</strong> Test association between two categorical variables</p>
            <p><strong>Assumptions:</strong></p>
            <ul>
                <li>Both variables categorical</li>
                <li>Independent observations</li>
                <li>Expected frequency ≥ 5 in each cell (use Fisher's exact test if not met)</li>
            </ul>
            <p><strong>Python/R code:</strong></p>
            <code>scipy.stats.chi2_contingency(contingency_table)</code><br>
            <code>chisq.test(table(var1, var2))</code>
            <p><strong>Effect size:</strong> Cramér's V</p>
            </div>
            """, unsafe_allow_html=True)
        
        else:  # One continuous, one categorical
            st.markdown("---")
            st.markdown("## 📋 Recommended Test:")
            
            st.markdown("""
            <div class="info-box">
            <p>With one continuous and one categorical variable, you're actually <strong>comparing groups</strong>!</p>
            <p>👆 Go back and select "Compare groups (means or medians)" option</p>
            <p>Use the categorical variable to define your groups, and compare the continuous variable across those groups.</p>
            </div>
            """, unsafe_allow_html=True)
    
    elif question_type == "Predict an outcome from predictors":
        st.subheader("2️⃣ What type of outcome variable do you have?")
        outcome_type = st.radio("",
                               ["Continuous",
                                "Binary (yes/no)",
                                "Categorical (3+ categories)"])
        
        st.markdown("---")
        st.markdown("## 📋 Recommended Test:")
        
        if outcome_type == "Continuous":
            st.markdown("""
            <div class="success-box">
            <h3>✅ Linear Regression</h3>
            <p><strong>Purpose:</strong> Predict continuous outcome from one or more predictors</p>
            <p><strong>Types:</strong></p>
            <ul>
                <li><strong>Simple:</strong> One predictor</li>
                <li><strong>Multiple:</strong> Multiple predictors</li>
            </ul>
            <p><strong>Assumptions:</strong></p>
            <ul>
                <li>Linear relationship</li>
                <li>Independence of residuals</li>
                <li>Homoscedasticity (constant variance)</li>
                <li>Normality of residuals</li>
                <li>No multicollinearity</li>
            </ul>
            <p><strong>Python/R code:</strong></p>
            <code>from sklearn.linear_model import LinearRegression</code><br>
            <code>lm(outcome ~ predictor1 + predictor2, data)</code>
            <p><strong>Effect size:</strong> R² (proportion of variance explained)</p>
            </div>
            """, unsafe_allow_html=True)
        
        elif outcome_type == "Binary (yes/no)":
            st.markdown("""
            <div class="success-box">
            <h3>✅ Logistic Regression</h3>
            <p><strong>Purpose:</strong> Predict binary outcome from one or more predictors</p>
            <p><strong>Assumptions:</strong></p>
            <ul>
                <li>Binary outcome</li>
                <li>Independent observations</li>
                <li>Linear relationship between predictors and log-odds</li>
                <li>No multicollinearity</li>
            </ul>
            <p><strong>Python/R code:</strong></p>
            <code>from sklearn.linear_model import LogisticRegression</code><br>
            <code>glm(outcome ~ predictor1 + predictor2, family=binomial, data)</code>
            <p><strong>Interpretation:</strong> Odds ratios, probability predictions</p>
            </div>
            """, unsafe_allow_html=True)
        
        else:  # Categorical
            st.markdown("""
            <div class="success-box">
            <h3>✅ Multinomial Logistic Regression</h3>
            <p><strong>Purpose:</strong> Predict categorical outcome (3+ categories) from predictors</p>
            <p><strong>Assumptions:</strong></p>
            <ul>
                <li>Categorical outcome with 3+ categories</li>
                <li>Independent observations</li>
                <li>No multicollinearity</li>
            </ul>
            <p><strong>Python/R code:</strong></p>
            <code>from sklearn.linear_model import LogisticRegression(multi_class='multinomial')</code><br>
            <code>nnet::multinom(outcome ~ predictor1 + predictor2, data)</code>
            </div>
            """, unsafe_allow_html=True)
    
    else:  # Test distribution or goodness of fit
        st.markdown("---")
        st.markdown("## 📋 Recommended Tests:")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            <div class="success-box">
            <h3>✅ Shapiro-Wilk Test</h3>
            <p><strong>Purpose:</strong> Test if data comes from normal distribution</p>
            <p><strong>Python/R code:</strong></p>
            <code>scipy.stats.shapiro(data)</code><br>
            <code>shapiro.test(data)</code>
            <p><strong>Note:</strong> Sensitive to sample size</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="success-box">
            <h3>✅ Kolmogorov-Smirnov Test</h3>
            <p><strong>Purpose:</strong> Test if data matches a specified distribution</p>
            <p><strong>Python/R code:</strong></p>
            <code>scipy.stats.kstest(data, 'norm')</code><br>
            <code>ks.test(data, 'pnorm')</code>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="info-box">
        <h4>💡 Tip:</h4>
        <p>Visual inspection (histograms, Q-Q plots) is often more informative than formal tests, 
        especially with large sample sizes where tests become overly sensitive.</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Decision tree flowchart
    st.subheader("📊 Test Selection Flowchart")
    
    st.markdown("""
    ```
    Research Question
    │
    ├─ Compare Groups?
    │  ├─ 2 Groups
    │  │  ├─ Independent
    │  │  │  ├─ Normal? → t-test
    │  │  │  └─ Non-normal? → Mann-Whitney U
    │  │  └─ Paired
    │  │     ├─ Normal? → Paired t-test
    │  │     └─ Non-normal? → Wilcoxon Signed-Rank
    │  └─ 3+ Groups
    │     ├─ Independent
    │     │  ├─ Normal? → ANOVA
    │     │  └─ Non-normal? → Kruskal-Wallis
    │     └─ Paired
    │        ├─ Normal? → Repeated Measures ANOVA
    │        └─ Non-normal? → Friedman
    │
    ├─ Test Association?
    │  ├─ Both Continuous
    │  │  ├─ Linear? → Pearson Correlation
    │  │  └─ Monotonic? → Spearman Correlation
    │  └─ Both Categorical → Chi-Square Test
    │
    └─ Predict Outcome?
       ├─ Continuous Outcome → Linear Regression
       ├─ Binary Outcome → Logistic Regression
       └─ Categorical Outcome → Multinomial Regression
    ```
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 2rem;">
    <p>📊 Interactive Guide to Hypothesis Testing</p>
    <p>Built with Streamlit | Statistical visualizations using Plotly</p>
    <p><em>Remember: Statistical significance doesn't always mean practical significance!</em></p>
</div>
""", unsafe_allow_html=True)

