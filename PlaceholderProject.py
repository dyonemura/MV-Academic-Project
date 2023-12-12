#!/usr/bin/env python
# coding: utf-8

# **If you lost points on the last checkpoint you can get them back by responding to TA/IA feedback**  
# 
# Update/change the relevant sections where you lost those points, make sure you respond on GitHub Issues to your TA/IA to call their attention to the changes you made here.
# 
# Please update your Timeline... no battle plan survives contact with the enemy, so make sure we understand how your plans have changed.

# # COGS 108 - EDA Checkpoint

# # Names
# 
# - Jingwei Guo
# - Sinclair Lim
# - Alejandro Vazquez
# - Alisa Vu
# - David Yonemura

# # Research Question

# Which of the following factors had the most influence on money velocity in the United States from 2000-2020: unemployment rate, interest rate, corporate profits after tax, or economic policy uncertainty index?
# 
# 

# ## Background and Prior Work

# 
# Money velocity is a crucial indicator of economic activity and represents the frequency with which a unit of money is used to buy domestically-produced goods and services within a specific period. For example, a money velocity of 2 measured over one quarter means that each dollar in the economy is used for an average of 2 transactions per quarter. There are a variety of factors that may influence the velocity of money, from the unemployment and inflation rates to stock performance and political stability. Understanding which factors most significantly impact money velocity in the U.S. can provide valuable insights for policymakers, investors, economists, and consumers alike. More specifically, this metric can help us understand the effectiveness of monetary policy changes, presence of liquidity traps, inflationary pressures, consumer confidence, shifts in savings habits, and overall efficiency of the financial system. It is a valuable indicator because it offers deeper insights into societal well-being, a dimension that other indicators such as Gross Domestic Product (GDP) often fail to account for.
# 
# Research shows that money velocity might be influenced by the "wealth effect”, which suggests that consumers spend more money when their wealth increases even if their income does not. Poterba (2000) explored this effect by examining how fluctuations in stock prices influenced consumer spending. They found that an appreciating stock market increases the net worth of households, leading to potential increases in spending, which implies a higher velocity of money<a name="cite_ref-1"></a>[<sup>1</sup>](#cite_note-1). Moreover, a 2003 study by Stock and Watson found that there is a modest relationship between stock returns and output growth but little evidence that asset prices can predict inflation, giving us insight into the effect of the stock market on output and inflation (two key components of money velocity)<a name="cite_ref-2"></a>[<sup>2</sup>](#cite_note-2).
#  
# Further research has been done on how the interest rate affects money velocity. Hetzel (1993) found that money velocity became more sensitive to changes in the interest rate during the 1980s, concluding that the velocity of money increased with higher interest rates because the opportunity cost of holding non-interest-bearing assets was higher<a name="cite_ref-3"></a>[<sup>3</sup>](#cite_note-3). Another more recent study by Roman Kozlov (2023) confirmed that interest rates and consumption are inversely related<a name="cite_ref-4"></a>[<sup>4</sup>](#cite_note-4). This has important implications for money velocity because if consumers are spending less, then velocity will be lower all else being equal. This allows stakeholders to uncover their precise impact on money velocity, advancing our understanding of economics indicators. With the various factors affecting the velocity of money at play, our group aims to quantify how significant these influences are.
# 
# 1. <a name="cite_note-1"></a> [^](#cite_ref-1) Anderson, R., Bordo, M., & Duca, J. (2016). Money and velocity during financial crises: From the great depression to the great recession (w22100; p. w22100). National Bureau of Economic Research. https://doi.org/10.3386/w22100
# 2. <a name="cite_note-2"></a> [^](#cite_ref-2) Ireland, P. N. (1991). Financial evolution and the long-run behavior of velocity: New evidence from us regional data [SSRN Scholarly Paper]. https://papers.ssrn.com/abstract=2126169
# 3. <a name="cite_note-3"></a> [^](#cite_ref-3) Stock, J. H., & Watson, M. W. (2003). Forecasting output and inflation: The role of asset prices. Journal of Economic Literature, 41(3), 788–829. https://www.princeton.edu/~mwatson/papers/Stock_Watson_JEL_2003.pdf
# 4. <a name="cite_note-4"></a> [^](#cite_ref-4) Kozlov, R. (2023). The effect of interest rate changes on consumption: An age-structured approach. Economies, 11(1), 23. https://doi.org/10.3390/economies11010023
# 

# # Hypothesis
# 

# 
# Among unemployment rate, interest rate, corporate profits after tax, and economic policy uncertainty index, we hypothesize that interest rate will have the most influence on money velocity in the United States between the years 2000-2020. This hypothesis is formulated based on the understanding that interest rates can directly impact borrowing costs, which can incentivize or disincentivize consumer spending and investment, and therefore significantly affect the speed at which money circulates within the economy. For instance, in a case where interest rates are higher, we would expect decreased consumer spending in addition to a lower money velocity.

# # Data

# The ideal dataset would be one large dataset, formatted in a semi-structured form such as csv or JSON, that included the factors of interest: unemployment rate, interest rate, and economic policy uncertainty index and the dependent variable, money velocity. The rows would be multi-indexed first by years then by quarter, so the variables of the observations can easily be compared with each other. For observation count, we are hoping there are observations for each year and each quarter within the year. That means we are ideally looking for 100 observations with no missing values. This dataset would preferably be already collected by a trustworthy source, such as the United States Department of the Treasury, since this type of information would already be of interest to this department. This also entails that it is free for the public to download and analyze, as it would be simpler than trying to webscrape.
# 
# While searching for real datasets, we came across several trustworthy websites, such as but not limited to: the Federal Reserve Economic Data or The World Bank. Given that across these websites, we have found all the data necessary for our research, our data is certainly obtainable and in the format desired. However, this data spans across different tables, which means the data will have to be merged together on our part, rather than simply found in one large dataset. Additionally, some datasets are not all in the same time series, where the frequency of the data is collected monthly, daily, quarterly, or even yearly, which means we will also have to tidy this data to keep all the variables in the same time series. Besides this, our data is mostly ideal.

# ## Data overview
# 
# These are the datasets we are using:
# 
# **[We updated the data descriptions]**
# 
# ### Dataset 1: Money Velocity
# - **Calculation**: Money velocity of M2 Money Stock= Quarterly Nominal GDP / Quarterly Average of M2 Money Stock
# - **Definition of Money velocity**: Money Velocity measures how frequently currency is used for domestic purchases. A rising velocity suggests increased economic transactions, indicating active spending. Monitoring velocity provides insights into consumer and business spending behavior (*Federal Reserve Bank of St. Louis*).
# - **Definition of Nominal GDP**: Nominal Gross Domestic Product is the total market value of all goods and services produced in a country's economy over a given period. Unlike other GDP measurements, nominal GDP is not adjusted to account for price changes from inflation and deflation (*Corporate Finance Institute*). 
# - **Definition of M2 Money Stock**: M1, M2, and MZM represent the spectrum of money supply. M2, since May 2020, includes M1 plus small-denomination time deposits and balances in retail MMFs. Seasonally adjusted M2 combines savings deposits, small-denomination time deposits, and retail MMFs. M1, the narrowest component, encompasses currency in circulation, traveler's checks, demand, and checkable deposits. A declining M1 velocity suggests reduced short-term consumption transactions (*Federal Reserve Bank of St. Louis*). 
# - **Dataset Name**:  Velocity of M2 Money Stock
# - **Link to the dataset**: https://fred.stlouisfed.org/series/M2V (*Federal Reserve Bank of St. Louis*).
# - **Number of observations**: 259
# - **Number of variables**: 2
# 
# ### Dataset 2: Federal Funds Effective Rate (Interest Rate)
#   - **Definition of The Federal Funds Effective Rate (Interest Rate)**: The Federal Funds Effective Rate is the weighted average interest rate at which depository institutions trade federal funds overnight, reflecting the cost of borrowing for banks. Determined through negotiations between lending and borrowing banks, it is influenced by the Federal Reserve's open market operations, impacting broader interest rates and serving as a key indicator in the U.S. financial market (*Board of Governors of the Federal Reserve System*). 
#   - **Dataset Name**: Federal Funds Effective Rate (Interest Rate)
#   - **Link to the dataset**: https://fred.stlouisfed.org/series/FEDFUNDS (*Board of Governors of the Federal Reserve System*). 
#   - **Number of observations**: 832
#   - **Number of variables**: 2
# 
# ### Dataset 3: Unemployment Rate
# - **Definition of Unemployment Rate**: The unemployment rate represents the number of unemployed as a percentage of the labor force. Labor force data are restricted to people 16 years of age and older, who currently reside in 1 of the 50 states or the District of Columbia, who do not reside in institutions (e.g., penal and mental facilities, homes for the aged), and who are not on active duty in the Armed Forces (*U.S. Bureau of Labor Statistics*).
# - **Dataset Name**: Unemployment Rate
# - **Link to the dataset**: https://fred.stlouisfed.org/series/UNRATE (*U.S. Bureau of Labor Statistics*).
# - **Number of observations**: 302
# - **Number of variables**: 2
#   
# ### Dataset 4: Corporate Profits After Tax in Billions
# - **Definition of Corporate Profits After Tax**: Profits after tax without IVA and CCAdj is equal to Corporate Profit Before Tax (Book Profit) less taxes on corporate income. It consists of net dividends and undistributed corporate profits (U.S. Bureau of Economic Analysis). 
# - **Dataset Name**: Corporate Profits After Tax (without IVA and CCAdj)
# - **Link to the dataset**: https://fred.stlouisfed.org/series/CP (*U.S. Bureau of Economic Analysis*). 
# - **Number of observations**: 306
# - **Number of variables**: 2
# 
# ### Dataset 5: Economic Policy Uncertainty Index
# - **Definition of Economic Policy Uncertainty Index**: The Economic Policy Uncertainty Index is an index measuring the uncertainty level of economic policies founded by economic professors Scott R. Baker at Northwestern University, Nick Bloom at Stanford University, and Steven J. Davis at University of Chicago (*Economic Policy Uncertainty*). 
# - **Construction of Economic Policy Uncertainty Index**: The index is constructed using three components. The first component measures newspaper coverage of policy-related economic uncertainty, utilizing search results from 10 major U.S. newspapers. The second component incorporates data from the Congressional Budget Office on expiring federal tax code provisions. The third component utilizes the Federal Reserve Bank of Philadelphia's Survey of Professional Forecasters, gauging dispersion among forecasters' predictions on key macroeconomic variables to create indices of uncertainty about policy-related factors (*Economic Policy Uncertainty*). 
# - **Dataset Name**: Economic Policy Uncertainty Index
# - **Link to the dataset**: https://www.policyuncertainty.com/index.html (*Economic Policy Uncertainty*). 
# - **Number of observations**: 467
# - **Number of variables**: 4
# 
# ### Dataset 6: Quarterly Change in S&P500
# - **Definition of Quarterly Change in S&P500**: The S&P 500 is a stock market index that tracks the performance of 500 large companies listed on stock exchanges in the United States. The Quarterly Change in S&P 500, a leading U.S. stock market index, reflects the percentage difference in its value every quarter. 
# - **Dataset Name**:  Quarterly Change in S&P500
# - **Link to the dataset**: https://www.nasdaq.com/market-activity/index/spx/historical?page=1&rows_per_page=10&timeline=y10 (*National Association of Securities Dealers Automated Quotations*).
# - **Number of observations**: 246
# - **Number of variables**: 2
# 
# Each dataset holds crucial information about our project because they are our independent (Money Velocity) and dependent variables (the remaining) that we want to study. All of our datasets follow a straightforward structure, since every data point includes both a date and a numerical value. 
# 
# To process the data, we sourced the datasets from various reliable sources as shown above. We first ensured the numerical data adhered to the correct data type, such as integer or float. Then, we cleaned up the data by imputing them with binomial random values, leveraging the data of the surrounding neighbours.
# 
# We intend to utilise these datasets of the dependent variables to compare how significant they are to the independent variable and whether our hypothesis is true through time series analysis. We also decided to combine these data using a common time variable and in our case, it will be quartely. Because of this, we aggregated the data across days or months (if needed) into quarterly points so that each dataset is indexed by the same set of dates, taking the mean of the aggregated values.
# 

# ## Imports

# In[90]:


import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from matplotlib.colors import LinearSegmentedColormap


# ## Money Velocity

# In[91]:


# data downloaded from: https://fred.stlouisfed.org/series/M2V
df_money_velocity = pd.read_csv('M2V.csv')

# convert date column to datetime format
df_money_velocity['DATE'] = pd.to_datetime(df_money_velocity['DATE'])

# ensure data is sorted by date
df_money_velocity_mv = df_money_velocity.sort_values(by='DATE')

# Filter data to only include data from 2000 to 2020
df_money_velocity = df_money_velocity[(df_money_velocity['DATE'].dt.year >= 2000) 
                                      & (df_money_velocity['DATE'].dt.year <= 2020)]
df_money_velocity.reset_index(drop=True, inplace=True)

cleaned_df_money_velocity = df_money_velocity.set_index('DATE')

cleaned_df_money_velocity


# ## Federal Funds Effective Rate (Interest Rate)

# In[92]:


df_fedfunds = pd.read_csv('FEDFUNDS.csv')

# convert string to date time format, then filter for years before 2020 after 2000
df_fedfunds['DATE'] = pd.to_datetime(df_fedfunds['DATE'])
df_fedfunds = df_fedfunds[(df_fedfunds['DATE'].dt.year >= 1999) & (df_fedfunds['DATE'].dt.year <= 2020)]

# a function to clean up by quarters 
def filterbyquarters(df_fedfunds_Q, start_month, end_month):
    
    df_fedfunds_QX = df_fedfunds_Q[df_fedfunds_Q['DATE'].dt.month.between(start_month, end_month)] # filter by months
    df_fedfunds_QX = df_fedfunds_QX.groupby(df_fedfunds_QX['DATE'].dt.year).mean() # get the mean
    df_fedfunds_QX.reset_index(drop=True, inplace=True)
    df_fedfunds_QX['DATE'] = df_fedfunds_QX['DATE'].dt.date # change to date format
    df_fedfunds_QX['DATE'] = df_fedfunds_QX['DATE'].apply(lambda x: x.replace(day=1)) #replace day 31 with 01
    df_fedfunds_QX['DATE'] = df_fedfunds_QX['DATE'].apply(lambda x: x.replace(month=start_month)) #replace month with start_month
    df_fedfunds_QX = df_fedfunds_QX.round(2) # round the value off to 2 decimal places

    return df_fedfunds_QX

# perform cleaning up using above function on all four quarters
df_Q1 = filterbyquarters(df_fedfunds, 1, 3)
df_Q2 = filterbyquarters(df_fedfunds, 4, 6)
df_Q3 = filterbyquarters(df_fedfunds, 7, 9)
df_Q4 = filterbyquarters(df_fedfunds, 10, 12)

# merge the dataframes vertically
df_fedfunds = pd.concat([df_Q1, df_Q2, df_Q3, df_Q4])

# sort the df by year
df_fedfunds = df_fedfunds.sort_values(by='DATE')
df_fedfunds['DATE'] = pd.to_datetime(df_fedfunds['DATE'])
cleaned_df_fedfunds = df_fedfunds.set_index('DATE')
cleaned_df_fedfunds.rename(columns = {'FEDFUNDS':'Federal Funds Effective Rate (Interest Rate)'}, inplace = True)

cleaned_df_fedfunds = cleaned_df_fedfunds.drop(cleaned_df_fedfunds.index[:3]) # last quarter of 1999 is included in order to calculate change later
cleaned_df_fedfunds


# ## Unemployment Rate

# In[93]:


## Load data from https://fred.stlouisfed.org/series/UNRATE 
unemployment_rate = pd.read_csv('unemployment_rate.csv')

## Convert DATE column to pandas datetime object
unemployment_rate['DATE'] = pd.to_datetime(unemployment_rate['DATE'])

## Round UNRATE column to three decimal places
unemployment_rate = unemployment_rate.round(3)

## Filter data to years between 2000 and 2020 (inclusive)
unemployment_rate = unemployment_rate[(unemployment_rate['DATE'].dt.year >= 2000) & 
                                      (unemployment_rate['DATE'].dt.year <= 2020)]

## Reset index so first date starts at index 0
unemployment_rate.reset_index(drop = True, inplace = True)

## Rename UNRATE column to unemployment rate
unemployment_rate.columns = ['DATE', 'Unemployment Rate']

cleaned_unemployment_rate = unemployment_rate.set_index('DATE')
cleaned_unemployment_rate


# ## Corporate Profits After Tax in Billions

# In[94]:


## Load File
corp_profit_after_tax = pd.read_csv('corporate_profits_after_tax.csv')

## Data Cleaning
corp_profit_after_tax['DATE'] = pd.to_datetime(corp_profit_after_tax['DATE'])

## Filtering
cleaned_corp_profits = corp_profit_after_tax[(corp_profit_after_tax['DATE'].dt.year >= 1999) & (corp_profit_after_tax['DATE'].dt.year <= 2020)]

## Formatting
corp_profits_after_tax = cleaned_corp_profits.set_index('DATE')
corp_profits_after_tax.rename(columns = {'CP':'Corporate Profits After Tax (USD in Billions)'}, inplace = True)

corp_profits_after_tax = corp_profits_after_tax.drop(corp_profits_after_tax.index[:3]) # last quarter of 1999 is included in order to calculate change later
corp_profits_after_tax


# In[95]:


corp_profit_after_tax['CP_change'] = corp_profit_after_tax['CP'].diff()
corp_profit_after_tax = corp_profit_after_tax[(corp_profit_after_tax['DATE'].dt.year >= 2000) & (corp_profit_after_tax['DATE'].dt.year <= 2020)]
corp_profit_after_tax

corp_profit_after_tax['CP_change'] = corp_profit_after_tax['CP_change'].fillna(0)

john = cleaned_df_fedfunds.copy()
john['Int_change'] = john['Federal Funds Effective Rate (Interest Rate)'].diff()
dl = john.reset_index()
lol = dl[(dl['DATE'].dt.year >= 2000) & (dl['DATE'].dt.year <= 2020)]
lol
#corp_profit_after_tax
lol['Int_change'] = lol['Int_change'].fillna(0)
lol = lol.drop(columns=['Federal Funds Effective Rate (Interest Rate)'])
lol = lol.set_index('DATE')


# ## Economic Policy Uncertainty Index

# In[96]:


# data downloaded from: https://www.policyuncertainty.com/us_monthly.html
df_policy_uncert = pd.read_csv('US_Policy_Uncertainty_Data.csv')

# Function to determine the start date of the quarter
def get_quarter_start(year, month):
    if pd.isna(year) or pd.isna(month):
        return None
    year = int(year)
    if month <= 3:
        return f"{year}-01-01"
    elif month <= 6:
        return f"{year}-04-01"
    elif month <= 9:
        return f"{year}-07-01"
    else:
        return f"{year}-10-01"
    
# Apply the function to each row
df_policy_uncert['DATE'] = df_policy_uncert.apply(lambda x: 
                            get_quarter_start(x['Year'], x['Month']), axis=1)

# Convert the QUARTER column to datetime, handling None values
df_policy_uncert['DATE'] = pd.to_datetime(df_policy_uncert['DATE'], errors='coerce')

# ensure data is sorted by date
df_policy_uncert = df_policy_uncert.sort_values(by='DATE')

# Filter data to only include data from 2000 to 2020
df_policy_uncert = df_policy_uncert[(df_policy_uncert['DATE'].dt.year >= 2000) 
                                      & (df_policy_uncert['DATE'].dt.year <= 2020)]
df_policy_uncert.reset_index(drop=True, inplace=True)

# Group by the DATE column and calculate the mean of the Economic Policy Uncertainty Index
df_policy_uncert = df_policy_uncert.groupby('DATE')['Three_Component_Index'].mean()
df_policy_uncert = df_policy_uncert.reset_index()

# Rename the columns for clarity (EPU = Economic Policy Uncertainty)
df_policy_uncert.columns = ['DATE', 'Avg_EPU_Index']

# Formatting
cleaned_df_policy_uncert = df_policy_uncert.set_index('DATE')

cleaned_df_policy_uncert


# ## Quarterly Change in S&P 500 

# In[97]:


df_stockprices = pd.read_csv('S&P500.csv')
df_stockprices = df_stockprices[["Date", "Close*"]]
df_stockprices.columns = ["Date", "Close"]

# convert string to date time format, then filter for years before 2020 after 2000, but we take one quarter before 2000 to counter for change
df_stockprices['Date'] = pd.to_datetime(df_stockprices['Date'])
df_stockprices['Close'] = pd.to_numeric(df_stockprices['Close'].str.replace(',', ''), errors='coerce')
df_stockprices = df_stockprices[(df_stockprices['Date'].dt.year >= 1999) & (df_stockprices['Date'].dt.year <= 2020)]

# a function to clean up by quarters 
def filterbyquarters(df_stockprices_Q, start_month, end_month):
    
    df_stockprices_QX = df_stockprices_Q[df_stockprices_Q['Date'].dt.month.between(start_month, end_month)] # filter by months
    df_stockprices_QX = df_stockprices_QX.groupby(df_stockprices_QX['Date'].dt.year).mean() # get the mean
    df_stockprices_QX.reset_index(drop=True, inplace=True)
    df_stockprices_QX['Date'] = df_stockprices_QX['Date'].dt.date # change to date format
    df_stockprices_QX['Date'] = df_stockprices_QX['Date'].apply(lambda x: x.replace(day=1)) #replace day 31 with 01
    df_stockprices_QX['Date'] = df_stockprices_QX['Date'].apply(lambda x: x.replace(month=start_month)) #replace month with start_month
    df_stockprices_QX = df_stockprices_QX.round(2) # round the value off to 2 decimal places

    return df_stockprices_QX

# perform cleaning up using above function on all four quarters
df_stockprices_Q1 = filterbyquarters(df_stockprices, 1, 3)
df_stockprices_Q2 = filterbyquarters(df_stockprices, 4, 6)
df_stockprices_Q3 = filterbyquarters(df_stockprices, 7, 9)
df_stockprices_Q4 = filterbyquarters(df_stockprices, 10, 12)

# merge them back and sort by date
merged_df = pd.concat([df_stockprices_Q1, df_stockprices_Q2, df_stockprices_Q3, df_stockprices_Q4])
merged_df.sort_values(by='Date', inplace=True)
merged_df.reset_index(drop=True, inplace=True)

# cleaning up
merged_df['Close_Percentage_Difference'] = merged_df['Close'].pct_change() * 100
merged_df = merged_df.drop(index=[0, 1]) # drop the first two unnecessary rows
merged_df = merged_df[['Date', 'Close_Percentage_Difference']]
merged_df = merged_df.rename(columns={'Date': 'DATE', 'Close_Percentage_Difference': 'Change in S&P'})
merged_df['DATE'] = pd.to_datetime(merged_df['DATE'])
merged_df = merged_df.round(2) # round the value off to 2 decimal places
merged_df.set_index('DATE', inplace=True)
cleaned_df_stockchange = merged_df

cleaned_df_stockchange


# # Results
# 
# ## Exploratory Data Analysis
# 
# Carry out whatever EDA you need to for your project.  Because every project will be different we can't really give you much of a template at this point. But please make sure you describe the what and why in text here as well as providing interpretation of results and context.

# ### Data Merge

# In[98]:


# Concatenate dataframes into one single dataframe
finance_df = pd.concat([cleaned_df_fedfunds, cleaned_unemployment_rate, corp_profits_after_tax, 
                        cleaned_df_policy_uncert, cleaned_df_stockchange, cleaned_df_money_velocity, lol], axis=1)

# Variables for convenience
fed_funds_rate = finance_df.columns[finance_df.columns.get_loc("Federal Funds Effective Rate (Interest Rate)")]
unemployment_rate = finance_df.columns[finance_df.columns.get_loc("Unemployment Rate")]
corp_profits = finance_df.columns[finance_df.columns.get_loc("Corporate Profits After Tax (USD in Billions)")]
avg_EPU_index = finance_df.columns[finance_df.columns.get_loc("Avg_EPU_Index")]
delta_sp = finance_df.columns[finance_df.columns.get_loc("Change in S&P")]

# Variable for Line Charts
reset_index_df = finance_df.reset_index()

finance_df = finance_df.merge(corp_profit_after_tax, left_on='DATE', right_on = 'DATE')
finance_df = finance_df.drop(columns=['CP'])
finance_df


# ## Section 1 of EDA - Descriptive Analysis
# 
# Some more words and stuff.  Remember notebooks work best if you interleave the code that generates a result with properly annotate figures and text that puts these results into context.

# In[99]:


finance_description = finance_df.describe()
finance_description


# Here we can see some important statistical information about our the data we have chosen. We can see that besides Corporate Profits After Tax, Change in S&P, and Average EPU Index, the standard deviation or spread from the mean is relatively low. This tell us two things. First that for most of the variables, their data points are relatively close to the mean and do not have much variance. Second, it shows that these variables may not have outliers, or more conservatively, they have outliers that have little effect on the standard deviation. This can also be reversed, as those with high standard deviations may have many outliers or outliers that have a big effect. Thus we will create boxplots to check the general spread of values and outliers.

# In[100]:


plt.figure(figsize=(15, 6))
sns.boxplot(x=finance_df[fed_funds_rate],color='blue')


# In[101]:


#Size the figure
plt.figure(figsize=(15, 6))

#Plot the lineplot
Interest_Rate = sns.lineplot(data=reset_index_df, x='DATE', y='Federal Funds Effective Rate (Interest Rate)', marker='o', label='Federal Funds Effective Rate (Interest Rate)', color='blue')

#Add other graph elements
plt.title('Federal Funds Effective Rate (Interest Rate) Between 2000 and 2020')
plt.xlabel('Year')
plt.ylabel('Interest Rate')
plt.legend()
plt.show()


# In response to the global financial crisis that occurred in 2008, we can see that these weak economic conditions caused a big dip in interest rate, and maintained at a low rate for the next few years as the economy was trying to recover.

# In[102]:


interest_rate_outliers = finance_df.sort_values(fed_funds_rate, ascending=False)
interest_rate_outliers[:3]


# 

# In[103]:


plt.figure(figsize=(15, 6))
sns.boxplot(x=finance_df[unemployment_rate], color = 'red')
plt.xlabel("Unemployment Rate (%)")
plt.show()


# In[104]:


#Size the figure
plt.figure(figsize=(15, 6))

#Plot the lineplot
Unemployment_Rate = sns.lineplot(data=reset_index_df, x='DATE', y=unemployment_rate, marker='o', label='Unemployment Rate', color='red')

#Add other graph elements
plt.title('Unemployment Rate Between 2000 and 2020')
plt.xlabel('Year')
plt.ylabel('Unemployment Rate')
plt.legend()
plt.show()


# Due to the global financial crisis in 2008, the unemployment rate increased heavily because there were lower demands for goods and because labor is a key economic input, companies had to lay off workers. In 2020, the unemployment rate also peaked due to the COVID-19 outbreak. Because companies and businesses had to shutdown in order to contain the outbreak, millions of people lost their jobs.
# 

# In[105]:


plt.figure(figsize=(15, 6))
sns.boxplot(x=finance_df[corp_profits], color = 'green')
plt.xlabel("Corporate Profits After Tax in Billions")
plt.show()


# In[106]:


#Size the figure
plt.figure(figsize=(15, 6))

#Plot the lineplot
Corporate_Profits = sns.lineplot(data=reset_index_df, x='DATE', y=corp_profits, marker='o', label='Corporate Profits After Tax (USD in Billions)', color='green')

#Add other graph elements
plt.title('Corporate Profits After Tax in Billions Between 2000 and 2020')
plt.xlabel('Year')
plt.ylabel('Corporate Profits After Tax (USD in Billions)')
plt.legend()
plt.show()


# The 2008 global financial crisis also disrupted the regular pattern we would expect to see. Due to the mortgage crisis, financial institution losses, reduced consumer spending, and overall global economic slowdown, there was a significant decline in corporate profits.

# In[107]:


plt.figure(figsize=(15, 6))
sns.boxplot(x=finance_df[avg_EPU_index], color = 'purple')
plt.xlabel("Average Economic Policy Uncertainty (EPU) Index")
plt.show()


# In[108]:


# Size the figure
plt.figure(figsize=(15, 6))

# Plot the lineplot
Economic_Policy_Uncertainty = sns.lineplot(data=reset_index_df, x='DATE', y=avg_EPU_index, marker='o', label='Economic Policy Uncertainty Index', color='purple')

# Add other graph elements
plt.title('Average Economic Policy Uncertainty Index Between 2000 and 2020')
plt.xlabel('Year')
plt.ylabel('Average Economic Policy Uncertainty Index')
plt.legend()
plt.show()


# In 2020 there is a high peak in ecomonic policy uncertainty due to the outbreak of COVID-19. Because there was a lot of uncertainty surrounding the severity of the virus and how mandatory lockdowns being reinforced by the government would impact businesses and employment, uncertainty increased significantly.

# In[109]:


plt.figure(figsize=(15, 6))
sns.boxplot(x=finance_df['M2V'], color = 'orange')
plt.xlabel("Money Velocity")
plt.show()


# In[110]:


#Size the figure
plt.figure(figsize=(15, 6))

#Plot the lineplot
Money_Velocity = sns.lineplot(data=reset_index_df, x='DATE', y='M2V', marker='o', label='Money Velocity', color='orange')

#Add other graph elements
plt.title('Money Velocity Between 2000 and 2020')
plt.xlabel('Year')
plt.ylabel('Money Velocity')
plt.legend()
plt.show()


# Like we've seen throughout the other graphs, the two events that significantly impacted the regular patterns of the graph were the global financial crisis in 2008 and the COVID-19 outbreak in 2020. This is also reflected in this graph, as the decline in money velocity is more significant at 2008 and 2020.

# In[111]:


plt.figure(figsize=(15, 6))
sns.boxplot(x=finance_df[delta_sp], color = 'yellow')
plt.xlabel("Change in S&P")
plt.show()


# ## Section 2 of EDA - Pairplot, Trendlines, and Heatmaps
# 
# 

# Since we will be running OLS regression to explore correlations between independent variables and the dependent variable Money Velocity. We need to first test whether the assumptions are satisfied or not. We use the pairplot to comprehensively visualize the relationships between variables.
# 
# 1. **Linearity.** the relationship between the dependent and independent variables is linear. This ensures that changes in the independent variables have a consistent effect on the dependent variable, encompassing linearity in both coefficients and error terms.
# 
# 2. **No multicollinearity.** Independent variables are not perfectly correlated. Perfect collinearity hinders unique estimation of coefficients, making the model unstable.
# 
# 3. **No auto-correlation.** Errors are not systematically correlated over time. It implies that the residuals from the model are independent, and the occurrence of an error at one point in time does not predict errors at subsequent points, ensuring unbiased parameter estimates.
# 
# 4. **Homoscedasticity.** The variance of the error term is constant across all levels of the independent variables, preventing heteroskedasticity that can affect the efficiency of estimates.
# 
# **In this section 2 of EDA, we will be checking assumption 1 (linearity), assumption 2 (no multicollinearity), and assumption 4 (homoscedasticity).**

# In[112]:


plt.figure(figsize=(15, 6))
sns.pairplot(finance_df,kind="reg")
plt.show()


# **Assumption 1 (Linearity):** From the scatterplots of independent variables on the dependent variable, we identify **a strong linear negative relationship between Corporate Profits After Tax and M2V.** A rise in Corporate Profits After Tax is strongly correlated with a decrease in M2V money velocity. **A moderate linear negative relationship between Avg_EPU_Index and M2V.** A rise in EPU index is moderately associated with a decrease in M2V money velocity. **A weak linear negative relatinship between Change in S&P and M2V.** A rise in Change in S&P is weakly associated with a decrease in M2V money velocity. Federal Funds Effective Rate (Interest Rate) & M2V and Unemployment Rate & M2V, however, do not display linear relationships.
# 
# **Assumption 2 (No Multicollinearity):** From the scatterplots of independent variables on independent variables and also intuitively we identify that **there exist no perfect multicollinearity between independent variables. None of the independent variables is a linear combinition of the other.**
# 
# **Assumption 4 (Homoscedasticity):** From the scatterplots of independent variables on the dependent variable, we identify that the residuals vary across the independent variable, **we cannot assume homoscedasticity of the standard error.** Therefore, we will use the heteroscedastic-robust standard error for the OLS Regression.
# 
# ### Heatmap
# 
# Furthermore, in the heatmap below we show the pearson correlation coefficient between all of our variables. We can see that none of our independent variables appear to be strongly correlated, except for unemployment rate and federal funds rate. 
# 
# Because of the non-linear relationship between unemployment rate and money velocity, and the strong correlation between unemployment rate and federal funds rate, we will remove unemployment rate from our analysis moving forward. Using unemployment rate as an independent variable in our linear regression rate will give us results that are not a good fit.

# In[113]:


plt.figure(figsize=(8, 8))
cmap = LinearSegmentedColormap.from_list('custom_red_white_blue', ['red', 'white', 'blue'], N=256)
heatmap=sns.heatmap(finance_df.drop(columns=['DATE']).corr(),vmin=-1,vmax=1,annot=True, cmap=cmap)


# ### Adding New Variables
# 
# Because we are removing a variable from our analysis, we are going to add in two additional variables to take its place: **United States Gini Coefficient** and **majority party in congress** data.
# 
# ### Import Gini Coefficient Data
# 
# Put simply, the gini coefficient is a measure of wealth inequality from 0 to 1. 0 represents perfect wealth equality, and 1 represents perfect inequality. We are using this variable because it may have a positive relationship with money velocity. A country with high wealth inequality might have lower money velocity because the wealth is being hoarded by a few individuals who are not spending their money, whereas a country with low wealth inequality might have a higher money velocity because the wealth is distributed across more individuals.
# 
# Dataset Information:
# - **Definition of Gini Coefficient**: The Gini coefficient is a measure of income distribution within a population, commonly used in economics to gauge wealth inequality. It is represented as a number between 0 and 1, where 0 represents perfect wealth equality (everyone has the same income) and 1 signifies perfect inequality (all income is held by a single individual).
# - **Dataset Name**:  United States Gini Index
# - **Link to the dataset**: https://data.worldbank.org/indicator/SI.POV.GINI?locations=US (*The World Bank*).
# - **Number of observations**: 58
# - **Number of variables**: 2 (Gini Coefficient and year)

# In[114]:


# Read in gini coefficient data
gini_coef = pd.read_csv('gini_coefficient.csv')

# Filter to only include United States data
us_gini_coef = gini_coef.iloc[251:252].drop(columns=['Country Code', 'Indicator Name', 'Indicator Code'])

# Drop null columns
unnamed_cols = [col for col in us_gini_coef.columns if 'Unnamed' in col]
unnamed_null_cols = [col for col in unnamed_cols if us_gini_coef[col].isna().all()]
us_gini_coef = us_gini_coef.drop(columns=unnamed_null_cols)

# Transpose the dataframe
us_gini_coef = us_gini_coef.T
us_gini_coef.columns = us_gini_coef.iloc[0]
us_gini_coef = us_gini_coef[1:]

# Rename columns
us_gini_coef.columns = ['US Gini Coefficient']

# Filter data to only include data from 2000-2020
us_gini_coef.index = us_gini_coef.index.astype(int)
us_gini_coef = us_gini_coef[(us_gini_coef.index >= 2000) & (us_gini_coef.index <= 2020)]

# Convert yearly data to quarterly
quarterly_data = []
for year in us_gini_coef.index:
    for quarter_start in ['01-01', '04-01', '07-01', '10-01']:
        date = f"{year}-{quarter_start}"
        gini_value = us_gini_coef.loc[year, 'US Gini Coefficient']
        quarterly_data.append({'DATE': date, 'US Gini Coefficient': gini_value})
us_gini_coef = pd.DataFrame(quarterly_data)

us_gini_coef


# ### Import Majority Party in Congress Data
# 
# Describe dataset
# 
# Dataset Information
# 
# - **Definition**: Majority Party in Congress represents which party held the majority in congress in a given quarter, 1 is republican and 0 is democrat. 
# - **Dataset Name**:
# - **Link to the dataset**:
# - **Number of observations**:
# - **Number of variables**:

# In[163]:


df_party = pd.read_csv('1-20.csv')
f = df_party[(df_party['PartyStatus'] == 'Republican') | (df_party['PartyStatus'] == 'Democrat') | (df_party['PartyStatus'] == 'Other') & (df_party['Chamber'] == 'House')]
f['Seats'] = f['Seats'].replace('.', np.NaN).astype(float)
f
#d = f.groupby(['Years', 'Chamber', 'PartyStatus']).max().reset_index()
#d[(d['PartyStatus'] == 'Democrat')]
#a = d.set_index('Years')
#a
a = f.copy()
a['Years'] = pd.to_datetime(a['Years'].str.split('-', expand=True)[0])

# Group by 'Years' and find the party with the maximum seats for each year interval
idx = a.groupby(['Congress'])['Seats'].transform(max) == a['Seats']
ff = a[idx]

bruh = ff[(ff['Years'].dt.year >= 1999) & (ff['Years'].dt.year <= 2020)]

bruh.set_index('Years', inplace=True)

# Resample the data to quarterly frequency
df_quarterly = bruh.resample('Q').ffill()

# Sum the values for each quarter-year combination
df_quarterly['PartyStatus'] = df_quarterly['PartyStatus'].ffill()
df_quarterly.reset_index(inplace=True)

ll = 2019
lll = 2020
bruh = df_quarterly[(df_quarterly['Years'].dt.year >= ll) & (df_quarterly['Years'].dt.year <= lll)]

a = cleaned_df_money_velocity.reset_index()
g = a.copy()
b = g['DATE'].to_frame()
ddd = ['Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Democrat', 'Democrat', 'Democrat', 'Democrat', 'Democrat', 'Democrat', 'Democrat', 'Democrat', 'Democrat', 'Democrat', 'Democrat', 'Democrat', 'Democrat', 'Democrat', 'Democrat', 'Democrat', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Republican', 'Democrat', 'Democrat', 'Democrat', 'Democrat', 'Democrat', 'Democrat', 'Democrat', 'Democrat']
b['Party'] = ddd

def lmao(party):
    if party == 'Republican':
        return 1
    else:
        return 0
    
glo= b['Party'].apply(lmao)
party = glo.to_frame().reset_index()
party


# ### Concatenate new data to main dataframe

# In[116]:


# Concatenate gini coefficient data to main dataframe
finance_df_updated = pd.concat([finance_df, us_gini_coef, party], axis=1)
finance_df_updated = finance_df_updated.loc[:,~finance_df_updated.columns.duplicated()].copy()
finance_df_updated


# ### Create New Pair Plot
# In this pair plot we are looking for relationships between the newly added variables, US gini coefficient and majority party in congress, and the other independent variables.

# In[117]:


plt.figure(figsize=(15, 6))
sns.pairplot(finance_df_updated,kind="reg")
plt.show()


# ### New Heatmap
# In this heatmap we are checking the pearson correlation coefficient between the newly added variables and the other independent variables. Fortunately for our analysis, neither appears to be too strongly correlated with any of our other independent variables.

# In[118]:


plt.figure(figsize=(8, 8))
heatmap2=sns.heatmap(finance_df_updated.drop(columns=['DATE']).corr(),vmin=-1,vmax=1,annot=True, cmap=cmap)


# ## Section 3 of EDA - Identifying Outliers: 

# ### 1) Federal Funds Effective Rate (Interest)

# In[138]:


# finding the outliers from Federal Funds Effective Rate (Interest)
data = finance_df_updated[fed_funds_rate]
Q1 = data.quantile(0.25)
Q3 = data.quantile(0.75)
IQR = Q3 - Q1
outlier_threshold = 1.5
outliers = (data < Q1 - outlier_threshold * IQR) | (data > Q3 + outlier_threshold * IQR)
print(data[outliers])


# From both our boxplot and the above code, we can see that there are three main outliers in the year 2000. 
# 
# Prior to early 2000s, the prevalence of low interest rates facilitated an increase in startup companies. The inevitable burst of the Dot-Com Bubble led to an uncontrollable inflation within the economy. It is likely that in response, the Federal Reserve hiked interest rates in order to counter inflation to maintain affordability for the general public. 

# ### 2) Average Economic Policy Uncertainty (EPU) Index

# In[139]:


# finding the outliers from Average Economic Policy Uncertainty (EPU) Index
Q1 = finance_df_updated[avg_EPU_index].quantile(0.25)
Q3 = finance_df_updated[avg_EPU_index].quantile(0.75)
IQR = Q3 - Q1
outlier_threshold = 1.5
outliers = (finance_df[avg_EPU_index] < Q1 - outlier_threshold * IQR) | (finance_df[avg_EPU_index] > Q3 + outlier_threshold * IQR)
print(finance_df[avg_EPU_index][outliers])


# We can see that we have a single outlier in 2011 and three outliers in the year 2020.
# 
# The higher than usual average EPU in 2011 can be attributed to the simultaneous crises of the U.S. debt ceiling and the European Union debt crisis. These issues fostered stark contrasting views within governments. Similarly, in 2020, the onset of a global pandemic, COVID-19, left governments with uncertainty and challenged to determine their next course of action. Both these events resulted in widespread doubts about government and economic stability and naturally led to a higher average EPU.
# 

# ### 3) Quarterly Change in S&P500

# In[140]:


# finding the outliers from Quarterly Change in S&P500
Q1 =finance_df_updated[delta_sp].quantile(0.25)
Q3 = finance_df_updated[delta_sp].quantile(0.75)
IQR = Q3 - Q1
outlier_threshold = 1.5
outliers = (finance_df[delta_sp] < Q1 - outlier_threshold * IQR) | (finance_df[delta_sp] > Q3 + outlier_threshold * IQR)
print(finance_df.loc[outliers, [delta_sp]])


# There are two outliers in the early 2000s and three outliers in the late 2000s. 
# 
# Expanding on the above section (Federal Funds Effective Rate (Interest)), the Dot-Com Bubble in the early 2000s precipitated a sharp fall in the S&P500 prices because of the gargantuan increase in startup companies. In 2008, there was the most severe global financial crises since the great depression triggered by the collapse of the U.S. housing market. These factors led to economic uncertainty within the markets, explaining the sharp decline in the S&P500. 
# 
# Naturally, the outlier in 2009 was the effect of a rebound in the economy caused previously by the 2008 financial crisis. 

# ### Calculating Changes

# In[141]:


cleaned_df_fedfunds_change  = cleaned_df_fedfunds.diff()
cleaned_df_fedfunds_change = cleaned_df_fedfunds_change.drop(cleaned_df_fedfunds_change.index[:1])
cleaned_df_fedfunds_change


# In[142]:


corp_profits_after_tax_change = corp_profits_after_tax.diff()
corp_profits_after_tax_change = corp_profits_after_tax_change.drop(corp_profits_after_tax_change.index[0:1])
corp_profits_after_tax_change


# ## Section 4 of EDA - Autocorrelation Analysis
# In this section, we check **Assumption 3 (no auto-correlation).** We graph lag plots for each of our variables to check for autocorrelation and seasonality. A lag plot is a diagnostic tool used in time series analysis to examine whether time series data is random or has some sort of inherent structure or pattern. In a lag plot, data points from the original time series are plotted against their values at a previous time (lagged values). Knowing if there is autocorrelation present in our data will help us select the correct models for analysis.

# #### Money Velocity Lag Plot (Quarterly)

# In[143]:


# the lag_plot function requires the data to be a Series type
M2V_series = pd.Series(finance_df_updated['M2V']) 

# set figure size
plt.figure(figsize=(5,5))

# lag=1 means we are comparing each data point with the previous data point
# since our data is quarterly, we are comparing each quarter with the previous quarter
pd.plotting.lag_plot(M2V_series, lag=1) 

plt.title('Lag Plot of Money Velocity vs. Last Quarter’s Money Velocity')
plt.show()


# From the above plot we can see there is a strong positive autocorellation with 1-quarter differences in the data. Let's graph it again with the lag set to 4 to see the relationship of money velocity with its corresponding values from the previous year.

# #### Money Velocity Lag Plot (Yearly)

# In[144]:


# set figure size
plt.figure(figsize=(5,5))

# lag=4 means we are comparing each quarter's value with the previous years value from the same quarter
pd.plotting.lag_plot(M2V_series, lag=4) 

plt.title('Lag Plot of Money Velocity vs. Last Year’s Money Velocity')
plt.show()


# Once again, we can see that there is strong positive autocorrelation for the money velocity of one quarter compared to the money velocity from the same quarter of the previous year.

# #### Federal Funds Rate Lag Plot (Quarterly)

# In[145]:


# create Series for federal funds rate data
fed_funds_rate_series = pd.Series(finance_df_updated[fed_funds_rate]) 

# create plot
plt.figure(figsize=(5,5))
pd.plotting.lag_plot(fed_funds_rate_series, lag=1) 
plt.title('Lag Plot of Federal Funds Rate vs. Last Quarter’s Federal Funds Rate')
plt.show()


# Like the previous graphs, the federal funds rate also exhibits strong positive autocorrelation with lag set to 1. Intuitively this makes sense because the Federal Reserve does not drastically change the interest rate across months or quarters, instead it makes very small adjustments over a long period of time so as not to shock the economy. This means the interest rate for one quarter will likely be only a small change from the previous quarter's interest rate, if not the same. Lets take a look at a graph of the federal funds rate versus the previous years rate.

# #### Federal Funds Rate Lag Plot (Yearly)

# In[146]:


# create plot
plt.figure(figsize=(5,5))
pd.plotting.lag_plot(fed_funds_rate_series, lag=4) 
plt.title('Lag Plot of Federal Funds Rate vs. Last Year’s Federal Funds Rate')
plt.show()


# Interestingly, this plot is a lot more randomly scattered and exhibits much less of a pattern than the previous graph. Although it still appears that there is a weak positive correlation or even slight cyclical nature to the data given the vague circular shape. But this data is a bit tricky to visualize because a good portion of the points are clustered at (0,0), which represents when the Federal Reserve kept the interest rate close to 0 from 2009 to 2015.

# #### Unemployment Rate Lag Plot (Quarterly)

# In[147]:


# create Series for unemployment rate data
unemployment_rate_series = pd.Series(finance_df_updated[unemployment_rate]) 

# create plot
plt.figure(figsize=(5,5))
pd.plotting.lag_plot(unemployment_rate_series, lag=1) 
plt.title('Lag Plot of Unemployment Rate vs. Last Quarter’s Unemployment Rate')
plt.show()


# It seems we have a few outliers where the previous quarter's unemployment rate was much higher or lower than the  quarter being looked at. But there is still strong positive autocorrelation in unemployment rate with a 1-quarter difference. Now let's look at 1-year difference.

# #### Unemployment Rate Lag Plot (Yearly)

# In[148]:


# create plot
plt.figure(figsize=(5,5))
pd.plotting.lag_plot(unemployment_rate_series, lag=4) 
plt.title('Lag Plot of Unemployment Rate vs. Last Year’s Unemployment Rate')
plt.show()


# While there is a bit more spread in the data points, there is still a strong positive autocorrelation.

# #### Corporate Profits Lag Plot

# In[149]:


# create Series for corporate profits data
corp_profit_series = pd.Series(finance_df_updated[corp_profits]) 

# create plot
plt.figure(figsize=(5,5))
pd.plotting.lag_plot(corp_profit_series, lag=1) 
plt.title('Lag Plot of Corporate Profits vs. Last Quarter’s Corporate Profits')
plt.show()


# We can see that there is strong positive autocorrelation in our corporate profits data. This also makes sense intuitively because corporate profits generally don't change drastically between periods, unless under extreme economic circumstances like a recession. I will skip the yearly plot for this data as it looks essentially the same but the points are slightly more spread out.

# #### Average Economic Policy Uncertainty Index Lag Plot (Quarterly)

# In[150]:


# create Series for EPU data
EPU_series = pd.Series(finance_df_updated[avg_EPU_index]) 

# create plot
plt.figure(figsize=(5,5))
pd.plotting.lag_plot(EPU_series, lag=1) 
plt.title('Lag Plot of Avg. EPU Index vs. Last Quarter’s Avg. EPU Index')
plt.show()


# Interestingly, this data is a bit more scattered compared to the previous lag plots, but it still shows strong positive autocorrelation. This makes sense because uncertainty regarding economic policy likely won't shift drastically between one day and the next (or one quarter and the next in our case). It takes time for people to develop their stance on new economic policy, hence the correlation between average EPU index values and their previous values.

# #### Average Economic Policy Uncertainty Index Lag Plot (Yearly)

# In[151]:


# create plot
plt.figure(figsize=(5,5))
pd.plotting.lag_plot(EPU_series, lag=4) 
plt.title('Lag Plot of Avg. EPU Index vs. Last Year’s Avg. EPU Index')
plt.show()


# When we plot average EPU values against the previous year's values, it looks somewhat like a "shotgun" where the points are more scattered. While there is a lot more scatter than in previous graphs, there is still a weak positive autocorrelation.

# #### Change in S&P 500 (Quarterly)

# In[152]:


# create Series for Change in S&P 500 data
delta_sp_series = pd.Series(finance_df_updated[delta_sp]) 

# create plot
plt.figure(figsize=(5,5))
pd.plotting.lag_plot(delta_sp_series, lag=1) 
plt.title('Lag Plot of Change in SP500 vs. Last Quarter’s Change in SP500')
plt.show()


# There seems to be no autocorrelation in the change in S&P 500 data. This makes sense because stocks tend to follow a "random walk" where the movements in any given short period of time are mostly random.

# #### US Gini Coefficient (Yearly)

# In[153]:


# create Series for US Gini Coefficient data
gini_series = pd.Series(finance_df_updated['US Gini Coefficient']) 

# create plot
plt.figure(figsize=(5,5))
pd.plotting.lag_plot(gini_series, lag=4) 
plt.title('Lag Plot of US Gini Coefficient vs. Last Quarter’s Gini Coefficient')
plt.show()


# There doesn't appear to be any autocorrelation between the gini coefficient in one year versus the previous year. However, if we were to change the lag to be previous quarter in instead of previous year there would be strong autocorrelation since we had to copy the yearly values across each quarter in that given year.

# # Block Boostramping & Multivariate Regression Inference

# Block bootstrapping is a resampling technique used in the context of time series data regression when there is autocorrelation in the independent variables. Autocorrelation implies that the observations at different time points are correlated with each other, violating the assumption of independence typically required by standard bootstrap methods. Block bootstrapping is a way to account for this correlation structure in time series data.
# 
# The key idea behind block bootstrapping is to resample contiguous blocks or segments of observations from the time series instead of individual observations. By doing so, it preserves the temporal structure and dependencies within each block, making it a more suitable method for time series data.
# 

# **Data Preparation**: Convert time series data to a numpy array (data = finance_df.values).
# 
# **Block Size**: Define the block size as the total number of observations (block_size = data.shape[0]).
# 
# **Bootstrap Samples**: Specify 1000 bootstrap samples to be generated (num_bootstrap_samples = 1000).
# 
# **Bootstrapping Loop**: Iterate through bootstrap samples. Randomly choose indices with replacement to create a bootstrap sample using np.random.choice. Form contiguous blocks of observations based on the selected indices.
# Store each bootstrap sample in an array (bootstrapped_samples).
# 
# **Calculate Bootstrap Statistics**:Compute the mean for each variable across bootstrap samples (bootstrap_means = np.mean(bootstrapped_samples, axis=1)).
# 
# **Regression Analysis**:Utilize bootstrapped means for regression. Extract the dependent variable (y) and independent variables (X) from bootstrapped means.
# 
# **Regression Model Fitting**: Fit a multivariate regression model with heteroskedastic-robust standard errors using sm.OLS(cov_type='HC3').Present regression results using results.summary().

# In[181]:


finance_df_updated = finance_df_updated.drop(columns=['index'])
finance_df_updated = finance_df_updated.set_index('DATE')
finance_df_updated


# ### Original Regression Model

# We originally performed the multivariate regression with the dependent variable M2V and independent variables, namely Federal Funds Effective Rate (Interest Rate), Unemployment Rate, Corporate Profits After Tax, Avg_EPU_Index, and Change in S&P. The following is the regression result.

# In[203]:


import pandas as pd
import numpy as np
import statsmodels.api as sm

# Assuming finance_df_updated is your DataFrame
Xx = finance_df_updated.drop(columns=['M2V','US Gini Coefficient','Party','Int_change','CP_change'])
yy = finance_df_updated['M2V']

# Define a function that performs block bootstrapping
def block_bootstrap(X, y, block_size):
    n = len(X)
    num_blocks = int(np.ceil(n / block_size))
    indices = np.arange(n)
    bootstrap_indices = np.zeros((num_blocks, block_size), dtype=int)
    for i in range(num_blocks):
        bootstrap_indices[i] = np.random.choice(indices, size=block_size, replace=True)
    return X.iloc[bootstrap_indices.flatten()], y.iloc[bootstrap_indices.flatten()]

# Perform block bootstrapping on the data
X_boot, y_boot = block_bootstrap(Xx, yy, block_size=10)

# Fit a linear regression model to the bootstrapped data with heteroskedasticity-robust standard errors
model = sm.OLS(y_boot, X_boot).fit(cov_type='HC3')

print(model.summary())


# Before adjusting variables for the OLS regression, it is important to note that including Interest Rate, Unemployment Rate, Corporate Profits After Tax, Average_EPU_Index, and Change in S&P may lead to a strong multicollinearity problem. This issue arises due to significant correlations among these independent variables.
# 
# The heatmap analysis reveals that Avg_EPU_Index exhibits a relatively high positive correlation with Unemployment Rate, contributing to multicollinearity. Additionally, Federal Funds Effective Rate (Interest Rate) demonstrates strong correlations with Unemployment Rate, Corporate Profits After Tax, and Avg_EPU_Index.
# 
# To address this multicollinearity concern, the Unemployment Rate variable will be removed, and the Change in Interest Rate will be used instead of the Interest Rate variable. This strategic adjustment aims to mitigate the multicollinearity issue and enhance the reliability of the regression analysis.

# In[194]:


heatmap=sns.heatmap(finance_df.corr(),vmin=-1,vmax=1,annot=True, cmap=cmap)


# ### Adjusted Regression Model

# To address the challenge of multicollinearity, we addressed it by excluding the Unemployment Rate and replacing the Interest Rate variable with its change over time. Additionally, we substituted the Corporate Profit variable with its change. While removing the Unemployment Rate could result in a reduction of information available for the regression model, leading to less explained variation in the dependent variable (Y), we sought to enhance precision by introducing additional variables—specifically, the Gini Coefficient and the Party variable representing the majority party in Congress.
# 
# Subsequently, we conducted a multivariate regression with M2V as the dependent variable and the following independent variables: Avg_EPU_Index, Change in S&P, Change in Interest Rate, Change in Corporate Profit, Gini Coefficient, and Party.

# In[205]:


import pandas as pd
import numpy as np
import statsmodels.api as sm

# Assuming finance_df_updated is your DataFrame
Xx = finance_df_updated.drop(columns=['M2V', 'Unemployment Rate', 'Federal Funds Effective Rate (Interest Rate)', 'Corporate Profits After Tax (USD in Billions)'])
yy = finance_df_updated['M2V']

# Define a function that performs block bootstrapping
def block_bootstrap(X, y, block_size):
    n = len(X)
    num_blocks = int(np.ceil(n / block_size))
    indices = np.arange(n)
    bootstrap_indices = np.zeros((num_blocks, block_size), dtype=int)
    for i in range(num_blocks):
        bootstrap_indices[i] = np.random.choice(indices, size=block_size, replace=True)
    return X.iloc[bootstrap_indices.flatten()], y.iloc[bootstrap_indices.flatten()]

# Perform block bootstrapping on the data
X_boot, y_boot = block_bootstrap(Xx, yy, block_size=10)

# Fit a linear regression model to the bootstrapped data with heteroskedasticity-robust standard errors
model = sm.OLS(y_boot, X_boot).fit(cov_type='HC3')

print(model.summary())


# ### Interpretation of the Regression Results

# **Avg_EPU_Index (Average Economic Policy Uncertainty Index)**: A one-unit decrease in Avg_EPU_Index is associated with a 0.0027 increase in M2V, holding other variables constant. This suggests that a reduction in economic policy uncertainty is linked to a slight increase in money velocity.
# 
# **Change in S&P (Quarterly Change in S&P500)**: A one-unit decrease in the quarterly change in S&P500 is associated with a 0.0109 decrease in M2V. This implies that a negative change in the S&P500 index is linked to a reduction in money velocity.
# 
# **Int_change (Change in Interest Rate)**: A one-unit decrease in the change in interest rate is associated with a substantial decrease of 0.2037 in M2V. This indicates a strong negative relationship, suggesting that a decline in interest rates is associated with a significant reduction in money velocity.
# 
# **CP_change (Change in Corporate Profits After Tax)**: A one-unit increase in the change in corporate profits is associated with a 0.0007 increase in M2V. This implies that an increase in corporate profits is linked to a slight rise in money velocity.
# 
# **US Gini Coefficient**: A one-unit increase in the Gini Coefficient is associated with a 0.0509 increase in M2V. This suggests that higher wealth inequality is linked to an increase in money velocity.
# 
# **Party**: The coefficient for the Party variable is -0.0655. However, the coefficient is not statistically significant at the 0.05 significance level since the (p-value of 0.121 > 0.05 significance level), this suggests that the majority party in Congress may not have a significant impact on money velocity in this model.

# The **R-squared** value for the regression model is 98.9%, indicating that approximately 98.9% of the variability in the dependent variable, M2V (Money Velocity), can be accounted for by the changes in the independent variables. This high R-squared value signifies an excellent level of fitness for the model, suggesting that the selected regressors effectively capture and explain the variations observed in money velocity.

# ### Conclusion

# In conclusion, our analysis reveals statistically significant correlations between **Average Economic Policy Uncertainty, Change in S&P 500 Stock Price, Change in Interest Rate, Change in Corporate Profits After Tax, and US Gini Coefficient** with **Money Velocity** in the United States. 
# 
# This outcome holds significance as it provides valuable insights into the factors influencing money velocity. The identified relationships suggest that changes in economic policy uncertainty, stock market performance, interest rates, corporate profits, and wealth inequality play pivotal roles in impacting the speed of money circulation in the U.S. economy.
# 
# Specifically, we observe the following directions of the relationships:
# 
# 1. **Average Economic Policy Uncertainty (Avg_EPU_Index):** As economic policy uncertainty increases, money velocity tends to decrease.
# 
# 2. **Change in S&P 500 Stock Price (Change in S&P):** An improvement in the S&P 500 stock price is associated with an increase in money velocity.
# 
# 3. **Change in Interest Rate (Int_change):** A decrease in money velocity is associated with higher interest rates.
# 
# 4. **Change in Corporate Profits After Tax (CP_change):** An increase in corporate profits after tax corresponds to a rise in money velocity.
# 
# 5. **US Gini Coefficient:** Higher levels of wealth inequality, as indicated by an elevated Gini coefficient, are associated with a decrease in money velocity.
# 
# Understanding these directional associations contributes to a more comprehensive comprehension of economic dynamics and aids in making informed policy and investment decisions.

# # Ethics & Privacy

# We will consider the transparency and accountability principle specifically by maintaining transparency about data sources and the research process. We will clearly document the sources of financial and economics data and the steps taken in data processing and analysis to ensure accountability and transparency. 
# 
# 
# We will consider the unbiased data principle by mitigating biases in the data source. 
# For example, when we collect data about political stability, we will cross check data from multiple sources to ensure that the data well represents the reality instead of having political biases. 
# 
# 
# We will implement the continuous monitoring principle by regularly monitoring for potential unintended consequences. If the research reveals unexpected factors that influence money velocity, we will prospect and monitor for any unintended societal or economic impacts of the study result. For example, if the study reveals that big corporations or economic activities of a particular racial group have a huge weight in regulating money velocity, we will consider whether revealing this information might impose societal conflicts. 
# 
# 
# We will consider the public awareness principle by making the public aware of the project's purpose and potential impacts. Specifically, we will provide information to the public through clear project descriptions and public announcements, allowing individuals to make informed decisions about what this study is about and what the implication of the study be. 
# 
# 
# We will consider the harm minimization principle specifically by taking steps to prevent harm arising from the research. If findings indicate potential economic vulnerabilities, we will do our best to make suggestions and even collaborate with policymakers to mitigate negative economic consequences and prevent harm to society.

# # Team Expectations 

# 
# * *Be present for all meetings* - We expect each member of the team to be present at our designated meeting dates. This will ensure everyone stays on track for deadlines and understands what they need to do for that week.
# * *Have efficient and swift communication* - Everyone in the team should respond in a timely manner to group communications, especially when it pertains to upcoming deadlines.
# * *Meet all given deadlines* - Each member of the group should complete their agreed upon share of work before the deadlines.

# # Project Timeline Proposal

# | Meeting Date  | Meeting Time| Completed Before Meeting  | Discuss at Meeting |
# |---|---|---|---|
# | 11/19  | 1:30 PM  | Continue working on the project making sure to hit all the necessary components; make sure code is running correctly | Review/Edit each others code; Discuss if there is any issues or certain sections need to be reassigned |
# | 11/26  | 1:30 PM  | Finalize the necessary components for checkpoint #2 | Discuss/edit anything that needs to be changed for the project or the checkpoint |
# | 12/03  | 1:30 PM  | Complete analysis; Draft results/conclusion/discussion | Discuss/edit full project |
# | 12/10  | 1:30 PM | NA | Turn in Final Project & Group Project Surveys |
