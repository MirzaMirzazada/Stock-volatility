# Financial Volatility Modeling

## Overview

This project investigates the volatility dynamics of the S&P 500
using statistical analysis, rolling volatility, GARCH modeling,
and Monte Carlo simulation.

## Objectives

The project aims to:

1. Analyze historical market prices
2. Calculate logarithmic returns
3. Measure historical volatility
4. Analyze volatility clustering
5. Estimate a GARCH(1,1) model
6. Forecast volatility
7. Simulate future price paths using Monte Carlo methods
8. Evaluate volatility forecasts out-of-sample

## Methods

### Log Returns

r_t = ln(P_t / P_{t-1})

### Historical Volatility

Daily volatility is estimated using the standard deviation
of logarithmic returns.

Annualized volatility is calculated as:

σ_annual = σ_daily × √252

### Rolling Volatility

A 30-day rolling standard deviation is used to examine
changes in volatility over time.

### GARCH(1,1)

The conditional variance is modeled as:

σ²_t = ω + αε²_{t-1} + βσ²_{t-1}

### Monte Carlo Simulation

Geometric Brownian motion is used to generate multiple
possible future price paths.



## Historical Price

![S&P 500 Price](figures/price.png)

## Return Distribution

![Return Distribution](figures/return_distribution.png)

## Rolling Volatility

![Rolling Volatility](figures/rolling_volatility.png)

## GARCH Volatility

![GARCH](figures/garch_volatility.png)

## Monte Carlo Simulation

![Monte Carlo](figures/monte_carlo.png)