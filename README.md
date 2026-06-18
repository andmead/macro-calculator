# DAILY MACRO CALCULATOR

#### Video Demo: <URL HERE>

#### Description:

The Daily Macro Calculator takes input from the user in the form of their age, weight (in lbs or kg), height (in ft and in, or cm), their gender, and weekly activity level. Input gathered from the user is stored within a new class object. For ease of calculations, the weight if entered in lbs is converted to kg, and the height if entered in feet and inches is converted to cm in functions defined within the class. The properties of the newly created user class are then run through the "calories" function. Using the given arguments, the "calories" function calculates the user's BMR based on their gender, weight, height, and age, then multiplies the BMR by a number determined by their chosen activity level, the result is rounded and returned. Using the returned integer for the user's daily calorie amount, we call the "protein", "carbs", "fats", "saturated_fat", and "sugar" functions passing the calories in as the argument for each of them. Each of the aforementioned functions takes the calories passed in and runs them through a quick little equation and returns the rounded result of said equation, which we then print to the user via an "f string", displaying to them their daily macro goals.

### UserInput Class Properties

#### age

Takes the user's input for age and converts from string to int and sets self to the result.

#### weight

We first start off with an if statement to make sure the user input a value for weight, if not, we raise a ValueError. If there is a value, we use a regex to search for the numbers and unit of measurement the user gave, as well as ignoring casing and trailing whitespace or checking for spacing between the number and unit of measurement (example: 100lbs and 100 lbs will both work). Once we check with an if statement that the regex successfully found what we were searching for, the numbers and unit of measurement are stored in capture groups, assigned to the "num" and "unit" variables respectively, num is converted to a float and using an if else statement we check if the unit given was "kg" or "lbs". If unit == "kg" we assign "self.weight" to num. If unit == "lbs", we convert lbs to kg by dividing num by 2.2046 and rounding to the nearest hundreths, then assigning the result to a variable "kg" which is then assigned to "self.weight".

#### height

Starting with an if statement to check for a value, if a string is found we use a regex to search for the numbers and units of measurement which are then added to capture groups. If the regex was successful, we assign the first two capture groups to the variables "height1" and "measurement1" respecetively. Using an if statement, we then check if measurement1 == "ft", if so we assign capture groups 3 and 4 to variables "height2", and "measurement2" respectively. Next we convert from feet and inches to centimeters, calling float() on height1 and multiplying it by 30.48 and assigning the result to variable "f", then calling float() on height2 and multiplying it by 2.54, assigning the result to variable "i". Creatinng one more variable "cm", we assign the result of adding our other two variables "f" and "i" together as the value, then set self.height to "cm" rounded to the tenths. If measurement1 was not "ft", but "cm" instead, we call int() on height1 and assign it to self.height.

#### gender

Takes the user's input for gender, checks if they entered "male", "m", "f" or "female", and sets self to the input if so.

#### activity_level

Takes the user's input for activity level, checks if they entered "sedentary", "lightly active", "moderately active", "active", or "very active", and sets self to the input if so.

### Functions

#### get_user_input

The "get_user_input" function does just as it's name suggests. Having inputs for each of the properties we need (age, weight, height, gender, activity level), we take the results of what the user has input and return them.

#### calories

To start the "calories" function we create two variables, "calories" and "bmr" then assign them each the integer 0. Using an if statement to check for the gender the user input, we calculate the user's BMR. Using another set of if/else statements, we multiply the user's BMR by a number determined by their input activity level, and return the rounded result.

#### protein

Taking the user's determined calories from the "calories" function as an argument, we multiply the calories by 0.30, round the result, and assign that to the "percent" variable. We then create the "grams" variable, and assign it the value of our "percent" variable devided by 4. We then return the "grams" variable.

#### carbs

Taking the user's determined calories from the "calories" function as an argument, we multiply the calories by 0.40, round the result, and assign that to the "percent" variable. We then create the "grams" variable, and assign it the value of our "percent" variable devided by 4. We then return the "grams" variable.

#### fats

Taking the user's determined calories from the "calories" function as an argument, we multiply the calories by 0.30, round the result, and assign that to the "percent" variable. We then create the "grams" variable, and assign it the value of our "percent" variable devided by 9. We then return the "grams" variable.

#### saturated_fat

Taking the user's determined calories from the "calories" function as an argument, we multiply the calories by 0.10, round the result, and assign that to the "percent" variable. We then create the "grams" variable, and assign it the value of our "percent" variable devided by 9. We then return the "grams" variable.

#### sugar

Taking the user's determined calories from the "calories" function as an argument, we multiply the calories by 0.10, round the result, and assign that to the "percent" variable. We then create the "grams" variable, and assign it the value of our "percent" variable devided by 4. We then return the "grams" variable.
