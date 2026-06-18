import re

class UserInput():
    def __init__(self, age, weight, height, gender, activity_level):
        self.age = age
        self.weight = weight
        self.height = height
        self.gender = gender
        self.activity_level = activity_level
    
    def __str__(self):
        return f"{self.age}, {self.weight}, {self.height}, {self.gender}, {self.activity_level}"
    
    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, age):
        if not age:
            raise ValueError("Invalid age")
        self._age = int(age)
        
    @property
    def weight(self):
        return self._weight
    
    @weight.setter
    def weight(self, weight):
        if not weight:
            raise ValueError("Invalid weight")
        
        get_unit = re.search(r'([1-9]{1}[0-9]{1,2}\.?[0-9]{0,2})\s?(lbs|kg)', weight.strip(), re.IGNORECASE)
        
        if not get_unit:
            raise ValueError("Invalid weight measurement")
        else:
            num = get_unit.group(1)
            unit = get_unit.group(2)
            num = float(num)
            
            if unit == "kg":
                self._weight = num
            else:
                kg = round(num / 2.2046, 2)
                self._weight = kg
    
    @property
    def height(self):
        return self._height
    
    @height.setter
    def height(self, height):
        if not height:
            raise ValueError("Invalid height")
        
        get_measurement = re.search(r'([1-9]|1[0-1]\.?[1-9]?)\s?(ft|cm)\s?([1-9]|1[0-1])\s?(in)', height.strip(), re.IGNORECASE)
        if not get_measurement:
            raise ValueError("Invalid height measurement")
        else:
            height1 = get_measurement.group(1)
            measurement1 = get_measurement.group(2)
            
            
            if measurement1 == "ft":
                height2 = get_measurement.group(3)
                measurement2 = get_measurement.group(4)
                
                f = float(height1) * 30.48
                i = float(height2) * 2.54
                cm = f + i
                self._height = round(cm, 1)
            else:
                self._height = int(height1)
                
    
    @property
    def gender(self):
        return self._gender
    
    @gender.setter
    def gender(self, gender):
        if gender not in ["male", "female", "m", "f"]:
            raise ValueError("Please enter 'male' or 'female'")
        self._gender = gender
        
    @property
    def activity_level(self):
        return self._activity_level

    @activity_level.setter
    def activity_level(self, activity_level):
        if activity_level not in ["sedentary", "lightly active", "moderately active", "active", "very active"]:
            raise ValueError("Invalid activity level")
        self._activity_level = activity_level
        
        
def main():
    user_stuff = get_user_input() 
    user = UserInput(*user_stuff)
    
    cal = calories(user.age, user.weight, user.height, user.gender, user.activity_level)
    prot = protein(cal)
    carb = carbs(cal)
    fat = fats(cal)    
    sfat = saturated_fat(cal)
    sug = sugar(cal)
    
    return print(f"Your daily macros: Calories: {cal}, Protein: {prot}g, Carbs: {carb}g, Fats: {fat}g, Saturated Fat: {sfat}g, Sugars: {sug}g")
    

def get_user_input():
    age = input("What is your age?: ")
    weight = input("How much do you weigh? (Please specify lbs or kg): ")
    height = input("What is your height? (Please specify ft and in, or cm): ")
    gender = input("What is your gender?: ")
    activity_level = input("What is your activity level? (Sedentary, Lightly Active, Moderately Active, Active, or Very Active): ")

    return (age, weight, height, gender, activity_level)


def calories(age, weight, height, gender, activity_level):
    bmr = 0
    calories = 0
    
    if gender in ['male', 'm']:
        bmr = (weight * 10) + (height * 6.25) - (age * 5) + 5
    elif gender in ['female', 'f']:
        bmr = (weight * 10) + (height * 6.25) - (age * 5) - 161
        
    if activity_level.lower() == "sedentary":
        calories = bmr * 1.2
    elif activity_level.lower() == "lightly active":
        calories = bmr * 1.375
    elif activity_level.lower() == "moderately active":
        calories = bmr * 1.55
    elif activity_level.lower() == "active":
        calories = bmr * 1.725
    elif activity_level.lower() == "very active":
        calories = bmr * 1.9
        
    return round(calories)


def protein(cal):
    # 30% of calories. if on 2k diet: 2000 x 0.30 == 600 calories. 600 / 4 == 150g
    percent = round(float(cal) * 0.30)
    grams = percent / 4
    return round(grams)

def carbs(cal):
    # 40% of calories. if on 2k diet: 2000 x 0.40 == 800 calories. 800 / 4 == 200g
    percent = round(float(cal) * 0.40)
    grams = percent / 4
    return round(grams)
    
def fats(cal):
    # 30% of calories. if on 2k diet: 2000 x 0.30 == 600 calories. 600 / 9 == 66.7g
    percent = round(float(cal) * 0.30)
    grams = percent / 9
    return round(grams)

def sugar(cal):
    # 10% of calories. if on 2k diet: 2000 x 0.10 == 200 calories. 200 / 4 == 50g
    percent = round(float(cal) * 0.10)
    grams = percent / 4
    return round(grams)
    
def saturated_fat(cal):
    # 10% of calories. if on 2k diet: 2000 x 0.10 == 200 calories. 200 / 9 == 22.2g
    percent = round(float(cal) * 0.10)
    grams = percent / 9
    return round(grams)

if __name__ == "__main__":
    main()