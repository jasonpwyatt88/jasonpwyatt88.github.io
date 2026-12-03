import pathlib
import sys
S = pathlib.Path(sys.argv[1] if len(sys.argv)>1 else "/mnt/project-files/portfolio-site")
RAW = len(sys.argv)>2
NAV = [("index.html","Home"),("projects.html","Projects"),("resume.html","Resume & Contact")]
GH = "https://github.com/jasonpwyatt88"

def page(fname, title, active, body, desc):
    nav = "".join(f'<a href="{h}"{" class=\"active\"" if h==active else ""}>{t}</a>' for h,t in NAV)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="site-header"><div class="wrap">
<a class="brand" href="index.html">Jason <span>Wyatt</span></a>
<nav class="nav">{nav}</nav>
</div></header>
<main class="wrap">
{body}
</main>
<footer class="site-footer"><div class="wrap">
Jason Wyatt &middot; Data analysis portfolio &middot; <a href="{GH}">GitHub</a> &middot; <a href="https://www.linkedin.com/in/jasonpwyatt/">LinkedIn</a>
</div></footer>
</body>
</html>
'''

def card(href, img, title, text, tags):
    t = "".join(f'<span class="tag">{x}</span>' for x in tags)
    return f'''<article class="card">
<a href="{href}"><img src="{img}" alt="{title} chart preview" loading="lazy"></a>
<div class="card-body"><div class="tags">{t}</div><h3>{title}</h3><p>{text}</p>
<a class="more" href="{href}">Read the case study &rarr;</a></div></article>'''

SEC="https://raw.githubusercontent.com/jasonpwyatt88/portfolio-analysis/main/reports/figures/" if RAW else "images/sectors/"
CARDS = card("project-sectors.html", SEC+"risk_return.png",
  "Do sector winners keep winning?",
  "A Python and SQL pipeline over 110 stocks in 11 sectors, testing which sector baskets beat the S&P 500 and whether past winners keep winning.",
  ["SQL","Python","Risk-adjusted return"]) + card("project-qqq.html","images/qqq/classification_comparison.png",
  "Can machine learning predict the Nasdaq-100?",
  "Nine models on 25 years of daily QQQ data, each tested against a naive baseline. None reliably beat it, and the project shows how to tell.",
  ["Python","scikit-learn","Time series"]) + card("project-mnq.html","images/mnq/fresh_period_evaluation.png",
  "How big will the next hour's price range be?",
  "Forecasting the next 60-minute range of Nasdaq-100 futures with a model frozen before an untouched three-week test.",
  ["Python","Regression","Validation"])

home = f'''
<section class="hero">
<p class="eyebrow">Data analyst &middot; Data Analytics &amp; AI student</p>
<h1>Hi, I'm Jason. I turn business data into clear, honest answers.</h1>
<p class="lede">I have more than five years of experience using sales and operations data to improve results, from building Excel KPI dashboards at MASA Global and FHIA Remodeling to running my own B2B resale business. I'm finishing a Bachelor of Applied Science in Data Analytics &amp; Artificial Intelligence at Broward College (expected May 2027) and looking for a junior data analyst or BI analyst role.</p>
<div class="btns"><a class="btn btn-primary" href="projects.html">See my projects</a><a class="btn btn-ghost" href="resume.html">Resume &amp; contact</a></div>
</section>

<h2>Featured projects</h2>
<div class="grid">{CARDS}</div>

<h2>What I work with</h2>
<div class="skills">
<div class="skill"><strong>Analytics &amp; BI</strong><span>Advanced Excel, SQL, Power BI, Tableau, Access</span></div>
<div class="skill"><strong>Python</strong><span>pandas, NumPy, scikit-learn, Jupyter</span></div>
<div class="skill"><strong>Analysis</strong><span>Data cleaning, KPI reporting, dashboards, statistical analysis, forecasting</span></div>
<div class="skill"><strong>AI tools</strong><span>Claude, ChatGPT and AI-assisted workflows</span></div>
</div>

<h2>Where I've used data at work</h2>
<div class="skills">
<div class="skill"><strong>Sales analytics</strong><span>Built an Excel dashboard and KPI reports tracking performance across MASA Global's Omni Sales Team.</span></div>
<div class="skill"><strong>Field sales operations</strong><span>Tracked appointments, conversion and revenue projections at FHIA Remodeling, and used lead data to plan routes.</span></div>
<div class="skill"><strong>Inventory &amp; forecasting</strong><span>Ran a B2B liquidation business on my own Excel inventory and sales forecasting tools.</span></div>
</div>
'''

projects = f'''
<section class="article">
<p class="eyebrow">Projects</p>
<h1>Case studies</h1>
<p class="lede">Each project starts with a business question, compares the results with a fair benchmark, and ends with a plain-English answer. Code and full notebooks are on GitHub.</p>
<div class="grid">{CARDS}</div>
<h2>In progress</h2>
<p>Next up: a SQL analysis of e-commerce orders, an Excel budget-vs-actuals report, a Power BI / Tableau dashboard, and a Python customer churn analysis.</p>
</section>
'''

qqq = f'''
<section class="article">
<p class="eyebrow">Case study &middot; Python &middot; Machine learning</p>
<h1>Can machine learning predict the Nasdaq-100?</h1>
<p class="lede">Can a model use 25 years of daily price data to predict tomorrow's return, or just whether the market will close up or down?</p>
<div class="answer"><b>Short answer: no model reliably beat a naive baseline.</b> That's the finding, and the project shows how to reach it honestly instead of reporting an accuracy number that looks good but means nothing.</div>
<div class="btns"><a class="btn btn-primary" href="{GH}/qqq-ml-forecasting">View code on GitHub</a><a class="btn btn-ghost" href="{GH}/qqq-ml-forecasting/blob/main/notebooks/qqq_market_prediction.ipynb">Open the notebook</a></div>

<div class="facts">
<div class="fact"><b>Data</b>QQQ &amp; VIX, Yahoo Finance</div>
<div class="fact"><b>Period</b>2000&ndash;2025, daily</div>
<div class="fact"><b>Rows</b>6,483 trading days</div>
<div class="fact"><b>Models</b>9 + LSTM</div>
</div>

<h2>The approach</h2>
<ul>
<li><b>Split by time:</b> trained on the first 80% of days and tested on the last 20% (late 2020 to 2025), so the models never see the future.</li>
<li><b>20 features:</b> lagged returns, moving averages, volatility, momentum, RSI, MACD, volume ratios and the daily VIX change.</li>
<li><b>Models:</b> Linear and Logistic Regression, Random Forest, Gradient Boosting, KNN, Naive Bayes, plus an LSTM neural network.</li>
<li><b>Fair comparison:</b> every model was scored against a "just guess" baseline.</li>
</ul>

<h2>Results</h2>
<div class="table-wrap"><table>
<tr><th>Task</th><th>Best model</th><th>Score</th><th>Naive baseline</th><th>Beat it?</th></tr>
<tr><td>Next-day return</td><td>Linear Regression</td><td>RMSE 0.0151</td><td>RMSE 0.0143</td><td>No</td></tr>
<tr><td>Next-day direction</td><td>Naive Bayes</td><td>55.4% accuracy</td><td>Always "up": 55.4%</td><td>Tie</td></tr>
<tr><td>5-day direction</td><td>Gradient Boosting</td><td>42.6% accuracy</td><td>Coin flip: 50%</td><td>No</td></tr>
<tr><td>Next-day return (LSTM)</td><td>LSTM</td><td>RMSE 0.0465</td><td>RMSE 0.0143</td><td>No</td></tr>
</table></div>

<h2>What I learned</h2>
<ul>
<li><b>High accuracy can be an illusion.</b> Two models hit 55% accuracy by predicting "up" almost every day, which is exactly what the market did on 55% of test days.</li>
<li><b>Simple beat complex.</b> Linear Regression had the lowest error of the trained models; the LSTM had the highest and clearly overfit.</li>
<li><b>Recent returns and volatility mattered most</b>, but their effect on accuracy was very small.</li>
</ul>

<div class="fig-row">
<figure><img src="images/qqq/regression_error_comparison.png" alt="Bar chart of regression error by model" loading="lazy"><figcaption>Regression error by model</figcaption></figure>
<figure><img src="images/qqq/classification_comparison.png" alt="Classification metrics by model" loading="lazy"><figcaption>Classification metrics by model</figcaption></figure>
<figure><img src="images/qqq/confusion_matrices.png" alt="Confusion matrices for classifiers" loading="lazy"><figcaption>Confusion matrices show models saying "up" almost every day</figcaption></figure>
<figure><img src="images/qqq/feature_importance.png" alt="Permutation feature importance" loading="lazy"><figcaption>Permutation feature importance</figcaption></figure>
</div>

<h2>Limitations</h2>
<p>One chronological split, price-based features only, and the LSTM used the test set for early stopping. Walk-forward validation and macro data are the natural next steps. Not investment advice.</p>
<p><b>Tools:</b> Python, pandas, NumPy, scikit-learn, TensorFlow/Keras, Matplotlib, seaborn, Jupyter</p>
</section>
'''

mnq = f'''
<section class="article">
<p class="eyebrow">Case study &middot; Python &middot; Forecasting</p>
<h1>How big will the next hour's price range be?</h1>
<p class="lede">Traders and risk managers need a quick read on how much the market might move. This project forecasts the next 60-minute high-to-low range of Micro E-mini Nasdaq-100 futures (MNQ) during the first 90 minutes of the trading day.</p>
<div class="answer"><b>Short answer:</b> a regularized Ridge model cut error 37% versus guessing the average, but it only tied a simple volatility rule of thumb (ATR). The model was frozen before the final test data was even downloaded.</div>
<div class="btns"><a class="btn btn-primary" href="{GH}/mnq-range-forecasting">View code on GitHub</a><a class="btn btn-ghost" href="{GH}/mnq-range-forecasting/blob/main/notebooks/mnq_range_forecasting.ipynb">Open the notebook</a></div>

<div class="facts">
<div class="fact"><b>Data</b>MNQ 5-minute bars</div>
<div class="fact"><b>Development</b>49 trading days</div>
<div class="fact"><b>Final test</b>15 untouched days</div>
<div class="fact"><b>Forecasts tested</b>270</div>
</div>

<h2>The approach</h2>
<ul>
<li><b>Clear question:</b> at each 5-minute mark from 9:30 to 10:55 a.m. ET, predict the next hour's range as a % of price.</li>
<li><b>Data checks:</b> every input file verified by fingerprint, with ordered timestamps and valid bars.</li>
<li><b>Leak-proof validation:</b> cross-validation split by whole trading days with a one-day gap, and scaling learned inside each training fold only.</li>
<li><b>Freeze, then test:</b> the model and evaluation rules were locked in writing before three new weeks of data were downloaded.</li>
<li><b>Is the difference real?</b> A 5,000-sample bootstrap over trading days checked whether the model truly beat the baseline.</li>
</ul>

<h2>Results on the untouched test period</h2>
<div class="table-wrap"><table>
<tr><th>Model</th><th class="num">MAE (pct. pts)</th><th class="num">RMSE (pct. pts)</th><th class="num">vs. average</th><th class="num">RMSE, $ per contract</th></tr>
<tr><td><b>Frozen Ridge (selected)</b></td><td class="num">0.162</td><td class="num"><b>0.209</b></td><td class="num"><b>37% lower</b></td><td class="num"><b>$127</b></td></tr>
<tr><td>ATR rule of thumb</td><td class="num"><b>0.156</b></td><td class="num">0.214</td><td class="num">34% lower</td><td class="num">$131</td></tr>
<tr><td>Development average</td><td class="num">0.233</td><td class="num">0.263</td><td class="num">reference</td><td class="num">$159</td></tr>
</table></div>

<h2>What I learned</h2>
<ul>
<li><b>Current volatility is genuinely informative</b> about the next hour's range. Both the model and the ATR rule clearly beat the average.</li>
<li><b>Ridge vs. ATR is a tie.</b> Ridge won on RMSE, ATR on MAE, and the bootstrap interval crossed zero.</li>
<li><b>Complexity didn't pay.</b> Random Forest and Gradient Boosting didn't beat the regularized linear model, and adding order flow data made them slightly worse.</li>
<li><b>The expected range shrinks through the morning</b>, from about 0.9% at the open to about 0.5% by 11 a.m.</li>
</ul>

<figure><img src="images/mnq/fresh_period_evaluation.png" alt="Final test error, forecasts and residuals" loading="lazy"><figcaption>Final test period: error, forecasts and residuals</figcaption></figure>
<div class="fig-row">
<figure><img src="images/mnq/cv_model_comparison.png" alt="Cross-validation error by model" loading="lazy"><figcaption>Cross-validation error by model</figcaption></figure>
<figure><img src="images/mnq/fresh_daily_stability.png" alt="Daily error on the final test" loading="lazy"><figcaption>Daily error on the final test</figcaption></figure>
</div>

<h2>Limitations</h2>
<p>About 13 weeks of data in total and only 15 test days, so it covers a narrow range of market conditions. It forecasts range size only, not direction or profit. Next step: keep the model frozen and extend the test over more weeks. Not investment advice.</p>
<p><b>Tools:</b> Python, pandas, NumPy, scikit-learn (Ridge, Lasso, splines, Random Forest, Gradient Boosting, pipelines), Matplotlib, Jupyter</p>
</section>
'''

sectors = f'''
<section class="article">
<p class="eyebrow">Case study &middot; SQL &middot; Python &middot; Finance analytics</p>
<h1>Do sector winners keep winning?</h1>
<p class="lede">Which stock sectors beat the S&amp;P 500 (SPY) from 2020 to 2026, did they beat it once risk is counted, and would picking last period's winners have worked?</p>
<div class="answer"><b>Short answer:</b> seven of 11 sectors beat SPY on total return, but only two beat it on a risk-adjusted basis. And picking past winners didn't work: the best sector combination from 2020&ndash;2023 finished 1,190th of 2,047 in 2024&ndash;2026.</div>
<div class="btns"><a class="btn btn-primary" href="https://github.com/jasonpwyatt88/portfolio-analysis">View code on GitHub</a><a class="btn btn-ghost" href="https://github.com/jasonpwyatt88/portfolio-analysis/blob/main/notebooks/analysis.ipynb">Open the notebook</a></div>

<div class="facts">
<div class="fact"><b>Universe</b>110 stocks, 11 sectors</div>
<div class="fact"><b>Period</b>Jan 2020 &ndash; Aug 2026, daily</div>
<div class="fact"><b>Rows</b>183,480 prices</div>
<div class="fact"><b>Combinations tested</b>2,047</div>
</div>

<h2>The approach</h2>
<ul>
<li><b>Pipeline:</b> Python downloads daily prices from Yahoo Finance and loads a SQLite database with 4 tables and 5 SQL views for daily, monthly and sector-level returns.</li>
<li><b>Data quality first:</b> the pipeline stops on bad data instead of producing silently wrong returns. Two stocks with unusable history (EA after delisting, EQR with gaps) were replaced with same-industry peers, and the trade-off was documented.</li>
<li><b>Two benchmarks:</b> SPY, plus an equal-weighted basket of all 110 stocks (EW110), so sector picking isn't confused with the effect of equal weighting.</li>
<li><b>Risk-adjusted:</b> compared sectors on Sharpe ratio, not just return.</li>
<li><b>Out-of-sample test:</b> chose the best of all 2,047 sector combinations on 2020&ndash;2023, then measured them on 2024&ndash;2026.</li>
</ul>

<h2>Results</h2>
<div class="table-wrap"><table>
<tr><th>Question</th><th>Answer</th></tr>
<tr><td>Sectors beating SPY on total return</td><td>7 of 11 (Information Technology led at 438%)</td></tr>
<tr><td>Sectors beating SPY on Sharpe ratio</td><td>2 of 11</td></tr>
<tr><td>Equal-weighted 110-stock basket vs SPY</td><td>Beat SPY on both return and Sharpe</td></tr>
<tr><td>Did 2020&ndash;2023 rankings predict 2024&ndash;2026?</td><td>Barely: rank correlation 0.117</td></tr>
<tr><td>Where the top-10 past winners landed</td><td>Median rank 1,296 of 2,047, worse than a random pick (1,024)</td></tr>
</table></div>

<h2>What I learned</h2>
<ul>
<li><b>Outperformance usually came with more risk.</b> Every sector that beat the benchmarks on annual return was also more volatile.</li>
<li><b>Past winners were really one bet.</b> All ten top combinations included Information Technology, so they rose and fell together.</li>
<li><b>Diversification matters.</b> Past winners were more correlated with each other (0.646) than the average sector pair (0.578).</li>
<li><b>Data checks are part of the analysis.</b> One dropped gap can quietly turn a multi-day move into a "one-day" return, so the pipeline proves there are none before calculating anything.</li>
</ul>

<figure><img src="{SEC}total_return.png" alt="Total return by sector, January 2020 to August 2026" loading="lazy"><figcaption>Total return by sector vs SPY and the equal-weighted benchmark</figcaption></figure>
<div class="fig-row">
<figure><img src="{SEC}risk_return.png" alt="Annualized return vs volatility by sector" loading="lazy"><figcaption>Return vs risk: points above the dashed line beat SPY's Sharpe ratio</figcaption></figure>
<figure><img src="{SEC}is_vs_oos_sharpe.png" alt="In-sample vs out-of-sample Sharpe for 2,047 combinations" loading="lazy"><figcaption>2020&ndash;2023 vs 2024&ndash;2026 Sharpe for every combination</figcaption></figure>
</div>
<figure><img src="{SEC}winner_correlation.png" alt="Correlation matrix of daily sector returns" loading="lazy"><figcaption>Correlation of daily returns across the 11 sectors</figcaption></figure>

<h2>Limitations</h2>
<p>The 10 stocks per sector were partly chosen for popularity, which likely pushes results up. The period includes the unusual 2020&ndash;2022 pandemic market, and the out-of-sample test uses one split rather than rolling windows. Next steps: a Tableau Public dashboard and rolling-window tests. Not investment advice.</p>
<p><b>Tools:</b> Python (pandas, Matplotlib), SQLite and SQL views, Jupyter, yfinance</p>
</section>
'''

resume = f'''
<section class="article">
<p class="eyebrow">Resume &amp; contact</p>
<h1>Jason Paul Wyatt</h1>
<p class="lede">Data-driven professional with more than five years of experience analyzing business metrics, improving processes and leading teams past their goals. Skilled in SQL and Excel, with a solid foundation in data cleaning, visualization and statistical analysis. Looking for a junior data analyst or entry-level BI analyst role.</p>

<div class="resume-section"><h2>Contact</h2>
<ul class="contact-list">
<li><b>GitHub:</b> <a href="{GH}">github.com/jasonpwyatt88</a></li>
<li><b>LinkedIn:</b> <a href="https://www.linkedin.com/in/jasonpwyatt/">linkedin.com/in/jasonpwyatt</a></li>
<li><b>Email:</b> <a href="mailto:jason.p.wyatt@gmail.com">jason.p.wyatt@gmail.com</a></li>
</ul></div>

<div class="resume-section"><h2>Experience</h2>
<div class="resume-item"><b>Intern</b><div class="when">Morph Systems &middot; 2026</div>
<ul><li>Research industries and competing software products, comparing features and business workflows to identify market opportunities.</li>
<li>Turn research findings into structured reports and application requirements, using generative AI to support research and prototyping.</li></ul></div>
<div class="resume-item"><b>Client Advisor / Inside Sales</b><div class="when">MASA Global &middot; Feb 2026 &ndash; Present</div>
<ul><li>Developed an Excel sales analytics dashboard used to track performance across the Omni Sales Team.</li>
<li>Built KPI reports identifying trends, conversion opportunities and month-over-month improvements.</li>
<li>Presented analytical findings that supported better sales decisions.</li></ul></div>
<div class="resume-item"><b>Field Marketing / Team Lead</b><div class="when">FHIA Remodeling &middot; Oct 2023 &ndash; Jan 2025</div>
<ul><li>Built and maintained Excel dashboards tracking daily appointments, conversion rates and revenue projections for a three-person team.</li>
<li>Analyzed lead generation data to optimize routes and identify high-performing areas.</li>
<li>Used performance metrics to coach and train new hires, helping the team consistently exceed weekly targets.</li></ul></div>
<div class="resume-item"><b>Owner / Operator</b><div class="when">Pallet Simon Liquidations &middot; Feb 2021 &ndash; Jul 2023</div>
<ul><li>Developed Excel inventory tracking and sales forecasting tools to manage profit margins and stock rotation.</li>
<li>Analyzed market trend data to find profitable product categories and adjust buying strategy.</li>
<li>Founded and ran all operations of a B2B liquidation resale business, from purchasing to customer relationships.</li></ul></div>
<div class="resume-item"><b>Customer Care Professional / Value Generation Coach</b><div class="when">American Express &middot; May 2018 &ndash; Feb 2022</div>
<ul><li>Analyzed customer interaction and sales performance metrics to find opportunities for improvement.</li>
<li>Turned data-driven insights into coaching that improved service scores and sales conversion across the team.</li></ul></div>
</div>

<div class="resume-section"><h2>Education</h2>
<div class="resume-item"><b>Bachelor of Applied Science, Data Analytics &amp; Artificial Intelligence</b><div class="when">Broward College &middot; In progress, expected May 2027</div>
Coursework includes Machine Learning with Python 1 and 2.</div>
<div class="resume-item"><b>Associate in Arts, Mathematics</b><div class="when">Broward College</div></div>
</div>

<div class="resume-section"><h2>Technical skills</h2>
<p><b>Analytics &amp; BI:</b> Excel (advanced), SQL, Power BI, Tableau, Access<br>
<b>Programming:</b> Python, pandas, NumPy, scikit-learn, machine learning fundamentals<br>
<b>Analysis:</b> Data cleaning, data visualization, KPI reporting, dashboard development, statistical analysis<br>
<b>Tools:</b> Microsoft Office, CRM software<br>
<b>AI tools:</b> Claude, ChatGPT, AI-assisted and agentic workflows</p>
</div>
</section>
'''

for f,t,a,b,d in [
 ("index.html","Jason Wyatt | Data Analyst Portfolio","index.html",home,"Data analysis portfolio of Jason Wyatt."),
 ("projects.html","Projects | Jason Wyatt","projects.html",projects,"Data analysis case studies by Jason Wyatt."),
 ("project-sectors.html","Do Sector Winners Keep Winning? | Jason Wyatt","projects.html",sectors,"A SQL and Python study of 110 stocks across 11 sectors versus SPY."),
 ("project-qqq.html","Predicting the Nasdaq-100 | Jason Wyatt","projects.html",qqq,"Can machine learning predict QQQ? A case study."),
 ("project-mnq.html","Forecasting MNQ hourly range | Jason Wyatt","projects.html",mnq,"Forecasting the next hour's price range of MNQ futures."),
 ("resume.html","Resume & Contact | Jason Wyatt","resume.html",resume,"Resume and contact details for Jason Wyatt."),
]:
    h=page(f,t,a,b,d)
    if RAW: h=h.replace('images/qqq/','https://raw.githubusercontent.com/jasonpwyatt88/qqq-ml-forecasting/main/images/').replace('images/mnq/','https://raw.githubusercontent.com/jasonpwyatt88/mnq-range-forecasting/main/images/')
    (S/f).write_text(h)
print("ok")
