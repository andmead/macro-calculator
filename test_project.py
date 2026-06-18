from project import calories, protein, carbs, fats, sugar, saturated_fat


def test_calories():
    assert calories(28, 77.57, 177.8, "m", "lightly active") == 2409
    assert calories(30, 46.72, 157.5, "f", "moderately active") == 1768
    
    
def test_protein():
    assert protein(2409) == 181
    assert protein(1768) == 132
    
    
def test_carbs():
    assert carbs(2409) == 241
    assert carbs(1768) == 177
    
    
def test_fats():
    assert fats(2409) == 80
    assert fats(1768) == 59
    
    
def test_saturated_fats():
    assert saturated_fat(2409) == 27
    assert saturated_fat(1768) == 20
    
    
def test_sugar():
    assert sugar(2409) == 60
    assert sugar(1768) == 44