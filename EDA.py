import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots


# Categorical univariate analysis
def univariate_analysis_categorical(ndf, column, n):
    
    df = (
        ndf.groupby(column)[column]
        .count()
        .sort_values(ascending=False)
        .head(n)
        .reset_index(name="count")
    )

    # Highlight the most frequent category/categories
    max_count = df["count"].max()
    tdf = df[df["count"] == max_count]
    fdf = tdf[column].values
    t = len(fdf)


    fig = make_subplots(
        rows=1,
        cols=2,
        specs=[[{"type": "xy"}, {"type": "domain"}]],
        subplot_titles=(" Bar Chart", " Donut Chart"),
        column_widths=[0.5, 0.5]
    )

    # Bar Chart
    fig.add_trace(
        go.Bar(
            x=df[column],
            y=df["count"],
            text=df["count"],
            textposition="outside",
            marker=dict(
                color=df["count"],
                colorscale="Plasma",
                line=dict(color="white", width=1.5)
            ),
            hovertemplate="<b>%{x}</b><br>Count: %{y}<extra></extra>",
            showlegend=False
        ),
        row=1,
        col=1
    )

    # Donut Chart
    fig.add_trace(
        go.Pie(
            labels=df[column],
            values=df["count"],
            hole=0.45,
            textinfo="label+percent",
            pull=[0.08] * t + [0] * (n - t),
            marker=dict(line=dict(color="white", width=2)),
            hovertemplate="<b>%{label}</b><br>Count: %{value}<br>%{percent}<extra></extra>",
            showlegend=False
        ),
        row=1,
        col=2
    )

    fig.update_layout(
        template="plotly_white",
        width=1300,
        height=600,
        title=dict(
            text=f"Univariate Analysis on <b>{column}</b>",
            x=0.4,y=0.98,
            font=dict(size=24)
        ),
        margin=dict(l=30, r=30, t=80, b=30),
        font=dict(size=14),
        hovermode="x unified"
    )

    fig.update_xaxes(
        tickangle=35,
        showgrid=False,
        title_text=column,
        row=1,
        col=1
    )

    fig.update_yaxes(
        title_text="Occurrence",
        showgrid=True,
        gridcolor="lightgray",
        zeroline=False,
        row=1,
        col=1
    )

    

    
    # Generate report
    report = []
    report.append("")
    report.append("_______________ INFERENCE ___________________")
    report.append("")
    report.append(f"The most occurring {column} is:")
    report.append("")
    for i in fdf:
        report.append(f"  - {i}")
    report.append("")
    report.append(f"With an occurrence of {max_count} times")
    
    return fig, report

# Univariate Analysis on Continuous columns
# Univariate Analysis on Continuous columns
# Univariate Analysis on Continuous columns
def univariate_analysis_continuous(ndf, column, outlier_reduction=True):
    # Make a copy to avoid modifying original
    df = ndf.copy()
    
    if outlier_reduction:
        q1 = df[column].quantile(0.25)
        q3 = df[column].quantile(0.75)
        iqr = q3 - q1

        lower_bound = q1 - (1.5 * iqr)
        upper_bound = q3 + (1.5 * iqr)

        # Filter out outliers
        df = df[
            (df[column] > lower_bound) &
            (df[column] < upper_bound)
        ]
    
    fig = make_subplots(
        rows=1,
        cols=2,
        specs=[[{"type": "xy"}, {"type": "xy"}]],
        column_widths=[0.3, 0.7],
        subplot_titles=(" Box Plot", " Distribution")
    )

    # Box Plot
    fig.add_trace(
        go.Box(
            y=df[column],
            name=column,
            boxmean=True,
            marker=dict(color="#636EFA"),
            line=dict(width=2),
            hovertemplate="Value: %{y}<extra></extra>",
            showlegend=False
        ),
        row=1,
        col=1
    )

    # Histogram
    fig.add_trace(
        go.Histogram(
            x=df[column],
            nbinsx=30,
            marker=dict(
                color="#EF553B",
                line=dict(color="white", width=1)
            ),
            opacity=0.8,
            hovertemplate="<b>%{x:.2f}</b><br>Count: %{y}<extra></extra>",
            showlegend=False
        ),
        row=1,
        col=2
    )

    # Mean & Median (Histogram only)
    mean = df[column].mean()
    median = df[column].median()

    fig.add_trace(
        go.Scatter(
            x=[mean, mean],
            y=[0, df[column].value_counts().max()],
            mode="lines",
            line=dict(
                color="green",
                dash="dash",
                width=3
            ),
            name="Mean",
            hovertemplate=f"Mean = {mean:.2f}<extra></extra>",
            showlegend=True
        ),
        row=1,
        col=2
    )

    fig.add_trace(
        go.Scatter(
            x=[median, median],
            y=[0, df[column].value_counts().max()],
            mode="lines",
            line=dict(
                color="royalblue",
                dash="dot",
                width=3
            ),
            name="Median",
            hovertemplate=f"Median = {median:.2f}<extra></extra>",
            showlegend=True
        ),
        row=1,
        col=2
    )

    fig.update_layout(
        template="plotly_white",
        height=600,
        title=dict(
            text=f" Univariate Analysis of <b>{column}</b>",
            x=0.3, y=0.98,
            font=dict(size=24)
        ),
        margin=dict(l=30, r=30, t=80, b=30),
        font=dict(size=14),
        bargap=0.05
    )

    fig.update_xaxes(
        title_text=column,
        showgrid=False,
        row=1,
        col=2
    )

    fig.update_yaxes(
        title_text="Count",
        gridcolor="lightgray",
        zeroline=False,
        row=1,
        col=2
    )

    # ---------------- Report ---------------- #

    report = []
    report.append("")
    report.append("_______________ Inferences ________________")
    report.append("")

    temp = df[column].describe().reset_index()

    for i in range(len(temp)):
        report.append(f"{temp['index'][i]} : {temp[column][i].round(2)}")

    report.append("")

    # Outlier detection
    q1 = df[column].quantile(0.25)
    q3 = df[column].quantile(0.75)
    iqr = q3 - q1

    lower_bound = q1 - (1.5 * iqr)
    upper_bound = q3 + (1.5 * iqr)

    outliers = df[column][
        (df[column] < lower_bound) |
        (df[column] > upper_bound)
    ].count()

    report.append("Outliers -")
    report.append(f"There are {outliers} outliers present in {column}")
    report.append("")

    # Skewness
    skew = df[column].skew()

    report.append("Skewness -")
    if skew > 1:
        report.append(f"{column} is Highly Right Skewed")
    elif skew > 0.5:
        report.append(f"{column} is Moderately Right Skewed")
    elif skew < -1:
        report.append(f"{column} is Highly Left Skewed")
    elif skew < -0.5:
        report.append(f"{column} is Moderately Left Skewed")
    else:
        report.append(f"{column} is Approximately Symmetric")

    report.append("")

    # Kurtosis
    kurtosis = df[column].kurt()

    report.append("Kurtosis -")
    if kurtosis > 1:
        report.append(f"{column} has High Excess Kurtosis : Leptokurtic")
    elif kurtosis > 0.5:
        report.append(f"{column} has Moderate Excess Kurtosis : Leptokurtic")
    elif kurtosis < -1:
        report.append(f"{column} has Low Kurtosis : Strongly Platykurtic")
    elif kurtosis < -0.5:
        report.append(f"{column} has Negative Kurtosis : Platykurtic")
    else:
        report.append(f"{column} is Mesokurtic")

    return fig, report

# Bivariate analysis - Categorical & Continuous
def Biavriate_analysis_categorical_numerical(ndf, Categorical, Continuous, n, outlier_reduction=False):
    
    # Make a copy to avoid modifying original
    df = ndf.copy()
    
    if outlier_reduction:
        q1 = df[Continuous].quantile(0.25)
        q3 = df[Continuous].quantile(0.75)
        iqr = q3 - q1

        lower_bound = q1 - (1.5 * iqr)
        upper_bound = q3 + (1.5 * iqr)

        df = df[
            (df[Continuous] > lower_bound) &
            (df[Continuous] < upper_bound)
        ]

    df_grouped = (
        df.groupby([Categorical])[Continuous]
        .mean()
        .sort_values(ascending=False)
        .head(n)
        .reset_index()
    )

    max_count = df_grouped[Continuous].max()
    tdf = df_grouped[df_grouped[Continuous] == max_count]
    fdf = tdf[Categorical].values
    t = len(fdf)

    fig = make_subplots(
        rows=1,
        cols=2,
        specs=[[{"type": "xy"}, {"type": "domain"}]],
        subplot_titles=(" Mean Comparison", " Contribution"),
        column_widths=[0.45, 0.55]
    )

    # Bar Chart
    fig.add_trace(
        go.Bar(
            x=df_grouped[Categorical],
            y=df_grouped[Continuous],
            text=df_grouped[Continuous].round(2),
            textposition="outside",
            marker=dict(
                color=df_grouped[Continuous],
                colorscale="Inferno",
                line=dict(color="white", width=1.5)
            ),
            hovertemplate=
            f"<b>{Categorical}</b>: %{{x}}<br>"
            f"<b>Mean {Continuous}</b>: %{{y:.2f}}<extra></extra>",
            showlegend=False
        ),
        row=1,
        col=1
    )

    # pie Chart
    fig.add_trace(
        go.Pie(
            labels=df_grouped[Categorical],
            values=df_grouped[Continuous],
            hole=0,
            pull=[0.2] * t + [0] * (len(df_grouped) - t),
            textinfo="label+percent",
            marker=dict(
                line=dict(color="white", width=2)
            ),
            hovertemplate=
            "<b>%{label}</b><br>"
            "Mean: %{value:.2f}<br>"
            "Share: %{percent}<extra></extra>",
            showlegend=False
        ),
        row=1,
        col=2
    )

    fig.update_layout(
        template="plotly_white",
        width=1300,
        height=600,
        title=dict(
            text=f" Bivariate Analysis: <b>{Categorical}</b> vs <b>{Continuous}</b>",
            x=0.4,y=0.98,
            font=dict(size=24)
        ),
        font=dict(size=14),
        margin=dict(l=30, r=30, t=80, b=30),
        hovermode="x unified",
        transition=dict(duration=600)
    )

    fig.update_xaxes(
        tickangle=35,
        showgrid=False,
        title_text=Categorical,
        row=1,
        col=1
    )

    fig.update_yaxes(
        title_text=f"Mean {Continuous}",
        gridcolor="lightgray",
        zeroline=False,
        row=1,
        col=1
    )

    # Generate report
    report = []
    
    topdf = df.groupby([Categorical])[Continuous].mean().sort_values(ascending=False).head(1).reset_index()
    top_cat = topdf[Categorical][0]
    top_num = topdf[Continuous][0]
        
    report.append("")
    report.append("_________________ Inferences __________________")
    report.append("")
    report.append(f"The top {Categorical} is : {top_cat}")
    report.append(f"with {Continuous} of : {top_num:.2f}")
    report.append("")

    # Hypothesis testing
    if df[Categorical].nunique() == 2:
        from scipy.stats import ttest_ind
        cat_values = df[Categorical].unique()
        group1 = df[Continuous][df[Categorical] == cat_values[0]]
        group2 = df[Continuous][df[Categorical] == cat_values[1]]
        t_stat, p = ttest_ind(group1, group2)
        
        report.append("Hypothesis testing - Independent T test")
        report.append("")
        report.append(f"Test statistic : {t_stat:.4f}")
        report.append(f"P-value : {p:.4f}")
        report.append("")

        if p < 0.05:
            report.append(f"Reject H0: {Continuous} has significant influence on {Categorical}")
        else:
            report.append(f"Fail to reject H0: {Continuous} has no significant influence on {Categorical}")
    
    elif df[Categorical].nunique() > 2:
        from scipy.stats import f_oneway
        groups = []
        for i in df[Categorical].unique():
            groups.append(df[Continuous][df[Categorical] == i])
        t_stat, p = f_oneway(*groups)
        
        report.append("Hypothesis testing - One Way ANOVA")
        report.append("")
        report.append(f"Test statistic : {t_stat:.4f}")
        report.append(f"P-value : {p:.4f}")
        report.append("")

        if p < 0.05:
            report.append(f"Reject H0: {Continuous} has significant influence on {Categorical}")
        else:
            report.append(f"Fail to reject H0: {Continuous} has no significant influence on {Categorical}")
    
    return fig, report

# Correlation matrix
# Correlation matrix
def corr_cont(ndf, outlier_reduction=False):
    # Make a copy to avoid modifying original
    df = ndf.copy()
    
    if outlier_reduction:
        # For correlation, we want to remove outliers per column pair
        # But since we're computing full correlation matrix, we'll use robust correlation
        # OR we can use winsorization (capping outliers)
        
        numeric_cols = df.select_dtypes(include="number").columns
        
        # Option 1: Winsorize (cap outliers at percentiles)
        for col in numeric_cols:
            q1 = df[col].quantile(0.01)  # Use 1st percentile
            q99 = df[col].quantile(0.99)  # Use 99th percentile
            
            # Cap values at 1st and 99th percentile
            df[col] = df[col].clip(lower=q1, upper=q99)
        
        # Option 2: Or use Spearman correlation which is robust to outliers
        # corr = df.corr(method='spearman', numeric_only=True)
        
    # Calculate Pearson correlation
    corr = df.corr(numeric_only=True)
    
    fig = px.imshow(
        corr,
        text_auto=".2f",
        color_continuous_scale="inferno",
        zmin=-1,
        zmax=1,
        title="Correlation Heatmap" + (" (with outlier reduction)" if outlier_reduction else "")
    )
    fig.update_layout(height=1000, width=1100)
    fig.update_xaxes(
        tickfont=dict(size=18)
    )
    fig.update_yaxes(
        tickfont=dict(size=18)
    )
    
    # Generate report
    report = []
    report.append("")
    report.append("_________________ Correlation Insights __________________")
    report.append("")
    
    if outlier_reduction:
        report.append("Outlier reduction applied using winsorization (1st-99th percentile)")
        report.append("")
    
    # Find strong correlations
    strong_corr = []
    for i in range(len(corr.columns)):
        for j in range(i+1, len(corr.columns)):
            if abs(corr.iloc[i, j]) > 0.6:
                strong_corr.append((corr.columns[i], corr.columns[j], corr.iloc[i, j]))
    
    if strong_corr:
        report.append("Strong correlations found (|r| > 0.6):")
        for col1, col2, corr_val in strong_corr:
            direction = "positive" if corr_val > 0 else "negative"
            report.append(f"  - {col1} and {col2}: {corr_val:.3f} ({direction})")
    else:
        report.append("No strong correlations found (|r| > 0.6)")
    
    return fig, report
# Bivariate analysis - Continuous & Continuous
def Biavriate_analysis_numerical_numerical(ndf, Continuous1, Continuous2, outlier_reduction=False):
    # Make a copy to avoid modifying original
    df = ndf.copy()
    
    if outlier_reduction:
        qa1 = df[Continuous1].quantile(0.25)
        qa3 = df[Continuous1].quantile(0.75)
        iqra = qa3 - qa1
            
        lower_bound_a = qa1 - (1.5 * iqra)
        upper_bound_a = qa3 + (1.5 * iqra)

        qb1 = df[Continuous2].quantile(0.25)
        qb3 = df[Continuous2].quantile(0.75)
        iqrb = qb3 - qb1
            
        lower_bound_b = qb1 - (1.5 * iqrb)
        upper_bound_b = qb3 + (1.5 * iqrb)
        
        ofdf = df[
            ((df[Continuous1] > lower_bound_a) & (df[Continuous1] < upper_bound_a)) &
            ((df[Continuous2] > lower_bound_b) & (df[Continuous2] < upper_bound_b))
        ]
        
        # Check if dataframe is empty after filtering
        if len(ofdf) == 0:
            # If empty, use original data
            ofdf = df.copy()
            warning_msg = "Warning: Outlier reduction removed all rows. Using original data."
        else:
            warning_msg = None
    else:
        ofdf = df.copy()
        warning_msg = None
    
    # Calculate correlation
    cor = ofdf[Continuous1].corr(ofdf[Continuous2])
    
    # Custom color scale: green to neon yellow
    custom_colorscale = [
        [0, '#006400'],    # Dark green
        [0.2, '#228b22'],  # Forest green
        [0.4, '#32cd32'],  # Lime green
        [0.6, '#7cfc00'],  # Lawn green
        [0.8, '#ffff00'],  # Yellow
        [1, '#ccff33']     # Neon yellow
    ]
    
    # Create figure with better styling
    fig = make_subplots(
        rows=1, 
        cols=2, 
        specs=[[{"type": "xy"}, {"type": "xy"}]],
        subplot_titles=[
            f"<b>Scatter Plot</b>",
            f"<b>Density Heatmap</b>"
        ],
        column_widths=[0.5, 0.5]
    )
    
    # Scatter plot with custom colors
    scatter = go.Scatter(
        x=ofdf[Continuous1], 
        y=ofdf[Continuous2], 
        mode="markers",
        marker=dict(
            color=ofdf[Continuous2],
            colorscale=custom_colorscale,
            size=12,
            showscale=True,
            colorbar=dict(
                title=Continuous2,
                x=0.45,
                len=0.8,
                thickness=15,
                tickfont=dict(color='#e6e6e6'),
                title_font=dict(color='#e6e6e6')
            ),
            opacity=0.9,
            line=dict(
                width=1,
                color='#1a1a2e'
            )
        ),
        hovertemplate=f"<b>{Continuous1}</b>: %{{x:.2f}}<br><b>{Continuous2}</b>: %{{y:.2f}}<extra></extra>"
    )
    fig.add_trace(scatter, row=1, col=1)
    
    # Heatmap with contour
    heatmap = go.Histogram2dContour(
        x=ofdf[Continuous1], 
        y=ofdf[Continuous2], 
        colorscale=custom_colorscale,
        contours=dict(
            coloring='heatmap',
            showlabels=True,
            labelfont=dict(size=10, color='#e6e6e6')
        ),
        hovertemplate=f"<b>{Continuous1}</b>: %{{x:.2f}}<br><b>{Continuous2}</b>: %{{y:.2f}}<br><b>Count</b>: %{{z}}<extra></extra>",
        colorbar=dict(
            title="Density",
            x=1.0,
            len=0.8,
            thickness=15,
            tickfont=dict(color='#e6e6e6'),
            title_font=dict(color='#e6e6e6')
        )
    )
    fig.add_trace(heatmap, row=1, col=2)
    
    # Update layout with modern styling for dark mode
    fig.update_layout(
        width=1200,
        height=650,
        title=dict(
            text=f"<b>Bivariate Analysis of {Continuous1} vs {Continuous2}</b>" + (" (with outlier reduction)" if outlier_reduction else ""),
            x=0.35,
            y=0.99,
            font=dict(size=22, color='#e6e6e6')
        ),
        template="plotly_dark",
        hovermode='closest',
        plot_bgcolor='rgba(26, 26, 46, 0.8)',
        paper_bgcolor='rgba(26, 26, 46, 0)',
        font=dict(color='#e6e6e6'),
        margin=dict(l=60, r=60, t=80, b=60)
    )
    
    # Update axes for dark mode
    fig.update_xaxes(
        title_text=f"<b>{Continuous1}</b>",
        title_font=dict(size=14, color='#a8b2d1'),
        gridcolor='rgba(255,255,255,0.08)',
        zerolinecolor='rgba(255,255,255,0.15)',
        tickfont=dict(size=12, color='#a8b2d1'),
        row=1, col=1
    )
    fig.update_yaxes(
        title_text=f"<b>{Continuous2}</b>",
        title_font=dict(size=14, color='#a8b2d1'),
        gridcolor='rgba(255,255,255,0.08)',
        zerolinecolor='rgba(255,255,255,0.15)',
        tickfont=dict(size=12, color='#a8b2d1'),
        row=1, col=1
    )
    fig.update_xaxes(
        title_text=f"<b>{Continuous1}</b>",
        title_font=dict(size=14, color='#a8b2d1'),
        gridcolor='rgba(255,255,255,0.08)',
        zerolinecolor='rgba(255,255,255,0.15)',
        tickfont=dict(size=12, color='#a8b2d1'),
        row=1, col=2
    )
    
    # Perform hypothesis test
    from scipy.stats import pearsonr
    correlation, p_value = pearsonr(ofdf[Continuous1], ofdf[Continuous2])
    
    # Generate report with dark mode compatible formatting
    report = []
    report.append("")
    report.append("Bivariate Analysis Results")
    report.append("=" * 50)
    report.append("")
    
    if warning_msg:
        report.append(warning_msg)
        report.append("")
    
    report.append("Variables Analyzed:")
    report.append(f"  - {Continuous1}")
    report.append(f"  - {Continuous2}")
    report.append("")
    report.append("Correlation Coefficient:")
    report.append(f"  r = {cor:.4f}")
    report.append("")
    report.append("Pearson's Hypothesis Test:")
    report.append(f"  Test Statistic: {correlation:.4f}")
    report.append(f"  P-value: {p_value:.4f}")
    report.append("")
    
    if cor > 0.6:
        report.append("Strong Positive Correlation")
        report.append("  As one variable increases, the other tends to increase")
        report.append("")
        
        if p_value < 0.05:
            report.append(f"Reject H0: {Continuous1} and {Continuous2} are significantly related")
            report.append("  (p < 0.05 - Statistically Significant)")
        else:
            report.append("Fail to reject H0: No significant relationship")
            report.append("  (p >= 0.05 - Not Statistically Significant)")

    elif cor < -0.6:
        report.append("Strong Negative Correlation")
        report.append("  As one variable increases, the other tends to decrease")
        report.append("")
        
        if p_value < 0.05:
            report.append(f"Reject H0: {Continuous1} and {Continuous2} are significantly related")
            report.append("  (p < 0.05 - Statistically Significant)")
        else:
            report.append("Fail to reject H0: No significant relationship")
            report.append("  (p >= 0.05 - Not Statistically Significant)")
            
    else:
        report.append("No Observable Correlation")
        report.append("  No strong linear relationship between the variables")
        report.append("")
        
        if p_value < 0.05:
            report.append(f"Reject H0: {Continuous1} and {Continuous2} are significantly related")
            report.append("  (p < 0.05 - Statistically Significant)")
        else:
            report.append("Fail to reject H0: No significant relationship")
            report.append("  (p >= 0.05 - Not Statistically Significant)")
    
    report.append("")
    report.append("=" * 50)
    report.append(f"Data Points Analyzed: {len(ofdf)}" + (" (outliers excluded)" if outlier_reduction else ""))
    
    # Return test statistics for glass boxes
    test_stats = {
        'test_statistic': correlation,
        'p_value': p_value,
        'significant': p_value < 0.05
    }
    
    return fig, report, test_stats





# Bivariate analysis - Categorical & Categorical
def Biavriate_analysis_Categorical_Categorical(ndf, Categorical1, Categorical2):

    df = ndf.groupby([Categorical1, Categorical2])[Categorical1].count().reset_index(name="count")

    # Define custom colors
    color_map = {
        'Yes': '#22c55e',  # Green for Yes
        'No': '#ef4444'    # Red for No
    }
    
    # Get unique categories from the data
    unique_cats = df[Categorical2].unique()
    
    # Create color mapping for all unique categories
    color_discrete_map = {}
    for cat in unique_cats:
        if str(cat).lower() == 'yes':
            color_discrete_map[cat] = '#22c55e'  # Green
        elif str(cat).lower() == 'no':
            color_discrete_map[cat] = '#ef4444'  # Red
        else:
            # For other categories, assign default colors
            color_discrete_map[cat] = '#3b82f6'  # Default blue

    fig = px.bar(
        df,
        x=Categorical1,
        y="count",
        color=Categorical2,
        barmode="relative",
        text_auto=True,
        color_discrete_map=color_discrete_map
    )

    fig.update_layout(
        template="plotly_white",
        height=600,
        width=1500,
        barnorm="percent",
        title=dict(
            text=f"Bivariate Analysis: <b>{Categorical1}</b> vs <b>{Categorical2}</b>",
            x=0.3,
            font=dict(size=24)
        ),
        margin=dict(l=30, r=30, t=80, b=30),
        hovermode="x unified",
        legend=dict(
            title=Categorical2,
            orientation="v",
            y=1,
            x=1,
            xanchor="right",
            yanchor="bottom",
            font=dict(size=14)
        ),
        transition=dict(duration=500)
    )

    fig.update_traces(
        marker_line_color="white",
        marker_line_width=1,
        hovertemplate=
        f"<b>{Categorical1}</b>: %{{x}}<br>"
        f"<b>{Categorical2}</b>: %{{fullData.name}}<br>"
        "Count: %{value}<br>"
        "Percentage: %{y:.1f}%<extra></extra>"
    )

    fig.update_xaxes(
        title_text=Categorical1,
        tickangle=35,
        showgrid=False,
        title_font=dict(size=16),
        tickfont=dict(size=15)
    )

    fig.update_yaxes(
        title_text="Percentage",
        ticksuffix="%",
        range=[0, 100],
        gridcolor="lightgray",
        title_font=dict(size=16),
        tickfont=dict(size=17.6)
    )

    # ---------------- Report ---------------- #

    report = []
    report.append("")
    report.append("---------------------- Inferences ----------------------")
    report.append("")

    from scipy.stats import chi2_contingency

    table = pd.crosstab(ndf[Categorical1], ndf[Categorical2])

    chi2, p, dof, expected = chi2_contingency(table)

    report.append("Chi-square test for independence")
    report.append("")
    report.append(f"Chi-square statistic: {chi2:.4f}")
    report.append(f"Degrees of freedom: {dof}")
    report.append(f"P-value: {p:.4f}")
    report.append("")

    if p < 0.05:
        report.append(f"Reject H0: {Categorical1} and {Categorical2} are significantly related")
    else:
        report.append("Fail to reject H0: No significant relationship")
    
    # Create test_stats dictionary for glass boxes
    test_stats = {
        'test_statistic': chi2,
        'p_value': p,
        'significant': p < 0.05
    }

    return fig, report, test_stats