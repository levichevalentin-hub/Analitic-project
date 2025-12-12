import os
import matplotlib.pyplot as plt
import seaborn
import pandas


script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, 'CROPS_USA.csv')
data = pandas.read_csv(file_path)

#(print(data))

# region #unique years and states + their amount

years_unique = data['Year'].unique()
years_unique_count =  data['Year'].nunique()

print(years_unique)
print(years_unique_count)


states_unique = data['State'].unique()
states_unique_count = data['State'].nunique()

print(states_unique)
print(states_unique_count)

# yes for 40 year, but only for 43/50 states

# endregion

# region #bar chart showing the sown area for each state for the year 2019

plt.rcParams['figure.figsize'] = [10, 7]

acres_2019 = data[data['Year'] == 2019]['Acres']
states_2019 = data[data['Year'] == 2019]['State']

seaborn.barplot(x=acres_2019 , y=states_2019 )

plt.title('Sown area for each state in 2019') 
plt.xlabel('Acres')
plt.ylabel('State')
plt.grid(axis='x', linestyle='--', alpha=0.6)
plt.tight_layout()

plt.show()

# endregion

# region #bar chart showing the production for each state for the year 2019

plt.rcParams['figure.figsize'] = [10, 7]

production_2019 = data[data['Year'] == 2019]['Production']
states_2019 = data[data['Year'] == 2019]['State']

seaborn.barplot(x=production_2019, y=states_2019)

plt.title('Production for each state in 2019') 
plt.xlabel('Acres')
plt.ylabel('State')
plt.grid(axis='x', linestyle='--', alpha=0.6)
plt.tight_layout()

plt.show()

# endregion

# region #getting yield for aech year

acres_usa = data.groupby('Year')['Acres'].sum()
production_usa = data.groupby('Year')['Production'].sum()

yield_usa = production_usa / acres_usa

years_unique = acres_usa.index.values

plt.rcParams['figure.figsize'] = [18, 7]
seaborn.barplot(x=years_unique, y=yield_usa)

plt.title('Yield for each year') 
plt.xlabel('years')
plt.ylabel('Yield')
plt.grid(axis='x', linestyle='--', alpha=0.6)
plt.tight_layout()

plt.show()

# endregion

# region # two strategies of predictionsб where:
#   predict_acres - multiplying the sown area for each year by the yield of the previous year
#   predict_yield - multiplying the yield for each year by the sown area of the previous year

pandas.set_option('display.float_format', lambda x: '%.2f' % x)


acres_usa = data.groupby('Year')['Acres'].sum()
production_usa = data.groupby('Year')['Production'].sum()

yield_usa = production_usa / acres_usa


predict_acres = acres_usa * yield_usa.shift(1)

predict_yield = yield_usa * acres_usa.shift(1)

print(predict_acres)
print()
print(predict_yield)

# endregion

# region # bar chat for the first strategy

acres_usa = data.groupby('Year')['Acres'].sum()
production_usa = data.groupby('Year')['Production'].sum()

yield_usa = production_usa / acres_usa

predict_acres = acres_usa * yield_usa.shift(1)

error_acres = production_usa - predict_acres

error_acres = error_acres.dropna()

years_numbers = error_acres.index.values


plt.rcParams['figure.figsize'] = [18, 7]
seaborn.barplot(x=years_numbers, y=error_acres)

plt.title('Yield for each year') 
plt.xlabel('years')
plt.ylabel('Yield')
plt.grid(axis='x', linestyle='--', alpha=0.6)
plt.tight_layout()

plt.show()

# endregion

# region # bar chat for the second strategy

acres_usa = data.groupby('Year')['Acres'].sum()
production_usa = data.groupby('Year')['Production'].sum()

yield_usa = production_usa / acres_usa

predict_yield = acres_usa.shift(1) * yield_usa

error_yield = production_usa - predict_yield

error_yield = error_yield.dropna()

years_numbers = error_yield.index.values


plt.rcParams['figure.figsize'] = [18, 7]
seaborn.barplot(x=years_numbers, y=error_yield)

plt.title('Yield for each year') 
plt.xlabel('years')
plt.ylabel('Yield')
plt.grid(axis='x', linestyle='--', alpha=0.6)
plt.tight_layout()

plt.show()

# endregion

# region #abs first and second

pandas.set_option('display.float_format', lambda x: '%.2f' % x)

acres_usa = data.groupby('Year')['Acres'].sum()
production_usa = data.groupby('Year')['Production'].sum()

yield_usa = production_usa / acres_usa

predict_acres = acres_usa * yield_usa.shift(1)

error_acres = production_usa - predict_acres
error_acres = error_acres.dropna()


predict_yield = acres_usa.shift(1) * yield_usa

error_yield = production_usa - predict_yield
error_yield = error_yield.dropna()


error_abs_acres = abs(error_acres)
error_abs_yield = abs(error_yield)

result_acres = error_abs_acres.sum() / error_abs_acres.count()
print(result_acres)

print("---")

result_yield =  error_abs_yield.sum() / error_abs_yield.count()
print(result_yield)

print("---")

if result_acres > result_yield:
    print("acres")
else:
    print("yield")
# endregion
