
import pandas as pd
data=pd.read_csv("updated_power_data.csv")
#print(f"so the data is:\n{data}")
x=data[['Wind_Speed','Blade_Angle','Rotor_Speed']]
y=data[['Power_Output']]


from sklearn.linear_model import LinearRegression
model=LinearRegression()
model.fit(x,y)#matrice method
print(f"the coefficients of Wind Speed,Blade Angle,Rotor Speed :{model.coef_}")       
print(f"the intercept is:\n{model.intercept_}")# constant value

Wind_Speed=float(input("Enter the Wind Speed: "))
Blade_Angle=float(input("Enter the Blade Angle: "))
Rotor_Speed=float(input("Enter the Rotor Speed: "))
print(f"the predicted Power Output is:\n{model.predict([[Wind_Speed,Blade_Angle,Rotor_Speed]])}")
#print(f"the predicted Power Output is:\n{model.predict([[9,11,100]])}")