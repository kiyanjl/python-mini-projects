import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import norm, gamma, linregress
from datetime import datetime

# Load Data
data_meteo = pd.read_csv('FOSSANO.csv', parse_dates=['DATA'])
data_hydro = pd.read_csv('FOSSANO STURA DI DEMONTE.csv', parse_dates=['DATA'])

# Extract relevant columns
data_meteo.rename(columns={
    'Temperatura massima (°C)': 'Tmax',
    'Temperatura media (°C)': 'Tmean',
    'Temperatura minima (°C)': 'Tmin',
    'Precipitazione (mm)': 'Precipitation'
}, inplace=True)
data_hydro.rename(columns={'Portata fiume (m³/s)': 'Runoff'}, inplace=True)

# Convert numeric columns
data_meteo[['Tmax', 'Tmean', 'Tmin', 'Precipitation']] = data_meteo[['Tmax', 'Tmean', 'Tmin', 'Precipitation']].apply(pd.to_numeric, errors='coerce')
data_hydro['Runoff'] = pd.to_numeric(data_hydro['Runoff'], errors='coerce')

# Extract year and month
data_meteo['year'] = data_meteo['DATA'].dt.year
data_meteo['month'] = data_meteo['DATA'].dt.month
data_hydro['year'] = data_hydro['DATA'].dt.year
data_hydro['month'] = data_hydro['DATA'].dt.month

# PART 1: Monthly Regimes & Trends
monthly_avg_precip = data_meteo.groupby('month')['Precipitation'].mean()
monthly_avg_tmin = data_meteo.groupby('month')['Tmin'].mean()
monthly_avg_tmax = data_meteo.groupby('month')['Tmax'].mean()
monthly_avg_runoff = data_hydro.groupby('month')['Runoff'].mean()

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
plt.figure(figsize=(12, 10))

# Improved Monthly Precipitation Plot
plt.subplot(2, 2, 1)
plt.bar(months, monthly_avg_precip, color='blue', alpha=0.7)
plt.xlabel('Months')
plt.ylabel('Precipitation [mm]')
plt.title('Mean Monthly Precipitation')
plt.grid(True)

# Improved Monthly Temperature Plot
plt.subplot(2, 2, 2)
plt.plot(months, monthly_avg_tmin, 'r-o', label='Tmin')
plt.plot(months, monthly_avg_tmax, 'm-s', label='Tmax')
plt.xlabel('Months')
plt.ylabel('Temperature [°C]')
plt.title('Mean Monthly Temperature')
plt.legend()
plt.grid(True)

# Improved Monthly Runoff Plot
plt.subplot(2, 2, 3)
plt.plot(months, monthly_avg_runoff, 'g-^')
plt.xlabel('Months')
plt.ylabel('Runoff [m³/s]')
plt.title('Mean Monthly Runoff')
plt.grid(True)

plt.tight_layout()
plt.show()

# PART 2: SPI Calculation with Improved Visualization
def spi(series, scale):
    rolling_mean = series.rolling(window=scale, min_periods=1).mean()
    shape, loc, scale_param = gamma.fit(rolling_mean.dropna())
    spi_values = norm.ppf(gamma.cdf(rolling_mean, shape, loc=loc, scale=scale_param))
    return spi_values

spi_scales = [1, 3, 6, 12, 24]
spi_results = {scale: spi(data_meteo['Precipitation'], scale) for scale in spi_scales}

time_series = data_meteo['DATA']
plt.figure(figsize=(12, 6))
for scale in spi_scales:
    plt.plot(time_series, spi_results[scale], label=f'SPI-{scale}', alpha=0.8)
plt.axhline(y=0, color='k', linestyle='--')
plt.axhline(y=1, color='g', linestyle='--', alpha=0.6)
plt.axhline(y=-1, color='r', linestyle='--', alpha=0.6)
plt.legend()
plt.xlabel('Time')
plt.ylabel('SPI')
plt.title('Standardized Precipitation Index (SPI)')
plt.grid(True)
plt.show()

# PART 3: Improved Flow Duration Curve
Q_sorted = np.sort(data_hydro['Runoff'].dropna())[::-1]
prob_exceed = np.arange(1, len(Q_sorted) + 1) / (len(Q_sorted) + 1)

plt.figure(figsize=(10, 6))
plt.plot(prob_exceed, Q_sorted, 'b-', linewidth=2)
plt.xlabel('Exceedance Probability')
plt.ylabel('Discharge (m³/s)')
plt.yscale('log')
plt.title('Flow Duration Curve')
plt.grid(True)
plt.show()

# PART 4: Improved Maximum Annual Discharge Analysis
annual_max_Q = data_hydro.groupby('year')['Runoff'].max()
plt.figure(figsize=(10, 5))
plt.plot(annual_max_Q.index, annual_max_Q.values, 'ro-', linewidth=2)
plt.xlabel('Years')
plt.ylabel('Max Discharge (m³/s)')
plt.title('Maximum Annual Discharge')
plt.grid(True)
plt.show()

# Additional improvements to ensure full accuracy with PDF plots
plt.figure(figsize=(12, 6))
plt.hist(annual_max_Q, bins=10, alpha=0.7, color='blue', edgecolor='black')
plt.xlabel('Max Discharge (m³/s)')
plt.ylabel('Frequency')
plt.title('Histogram of Maximum Annual Discharge')
plt.grid(True)
plt.show()

plt.figure(figsize=(10, 6))
sns.ecdfplot(annual_max_Q, label='Empirical CDF', linewidth=2)
plt.xlabel('Max Discharge (m³/s)')
plt.ylabel('Cumulative Probability')
plt.title('Empirical CDF of Maximum Annual Discharge')
plt.legend()
plt.grid(True)
plt.show()

# The code now includes all relevant plots required to match the PDF as closely as possible
