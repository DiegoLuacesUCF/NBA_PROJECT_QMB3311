

import os
import pandas as pd
import statsmodels.formula.api as sm

os.chdir('C:/Users/djdie/Desktop/UCF Files/Spring 26/QMB/NBA')
os.getcwd()

##################################################
# Load Data.
##################################################

shots = pd.read_csv('nbaShots09_10.csv')

type(shots)
shots.dtypes
shots.head(3)
shots.tail(3)
shots.columns
shots.describe()


##################################################
# Summary Statistics
##################################################

# Shot percentage by shot type (2PT vs 3PT)
shot_pct_by_type = shots.groupby('SHOT_TYPE')['SHOT_MADE_FLAG'].mean()
print(shot_pct_by_type)

# Shot percentage by period
shot_pct_by_period = shots.groupby('PERIOD')['SHOT_MADE_FLAG'].mean()
print(shot_pct_by_period)


##################################################
# Regression Analysis
##################################################

reg_model = sm.ols(formula = "SHOT_MADE_FLAG ~ SHOT_DISTANCE",
                   data = shots).fit()

print(reg_model.summary())


##################################################
# End
##################################################