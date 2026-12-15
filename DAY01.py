"""Day 01: Variables and Data Types — 15 solved exercises.
AI Engineering, Full Stack Development and Technical Interviews.
Run the entire file with Python 3, or copy individual sections into Jupyter.
"""

# %% Exercise 1 — Personal profile (sample values)
print('\nExercise 1 — Personal profile')
name = 'Amrith'
age = 23
height = 175.5
career_goal = 'AI Engineer'
is_student = True
print('Name:', name)
print('Age:', age)
print('Height:', height)
print('Career:', career_goal)
print('Student:', is_student)

# %% Exercise 2 — Identify data types
print('\nExercise 2 — Identify data types')
a = 100
b = 99.99
c = 'Python'
d = True
e = None
f = 3 + 5j
print(type(a), type(b), type(c), type(d), type(e), type(f), sep='\n')

# %% Exercise 3 — Type conversion
print('\nExercise 3 — Type conversion')
age = '25'
salary = '45000.50'
experience = 2
age = int(age)
salary = float(salary)
experience = str(experience)
print(age, type(age))
print(salary, type(salary))
print(experience, type(experience))

# %% Exercise 4 — Multiple and chained assignment
print('\nExercise 4 — Multiple assignment')
name, age, country = 'Alex', 22, 'India'
x = y = z = 100
print(name, age, country)
print(x, y, z)

# %% Exercise 5 — Dynamic typing
print('\nExercise 5 — Dynamic typing')
data = 100
print(data, type(data))
data = 99.5
print(data, type(data))
data = 'Artificial Intelligence'
print(data, type(data))
data = True
print(data, type(data))
data = None
print(data, type(data))
# Names can refer to objects of different types during execution.

# %% Exercise 6 — AI training configuration (simulation)
print('\nExercise 6 — AI training configuration')
model_name = 'Neural Network'
epochs = 100
learning_rate = 0.001
batch_size = 32
accuracy = 0.95
is_trained = False
model_path = None
print(model_name, type(model_name))
print(epochs, type(epochs))
print(learning_rate, type(learning_rate))
print(batch_size, type(batch_size))
print(accuracy, type(accuracy))
print(is_trained, type(is_trained))
print(model_path, type(model_path))
is_trained = True
model_path = 'model.pkl'
print('Training completed:', is_trained)
print('Model location:', model_path)

# %% Exercise 7 — User registration
print('\nExercise 7 — User registration')
user_id = 1001
username = 'alex_dev'
email = 'alex@example.com'
phone = '0987654321'
age = 23
is_verified = False
profile_picture = None
print('User ID:', user_id)
print('Username:', username)
print('Email:', email)
print('Phone:', phone)
print('Age:', age)
print('Is Verified:', is_verified)
print('Profile Picture:', profile_picture)
# Strings preserve leading zeros in phone numbers.
print('Phone converted to integer:', int(phone))

# %% Exercise 8 — AI prediction result (simulation)
print('\nExercise 8 — AI prediction result')
prediction = 'Dog'
confidence = 0.987
class_id = 2
inference_time = 0.045
is_successful = True
confidence_percentage = confidence * 100
print('Prediction:', prediction)
print('Confidence:', str(confidence_percentage) + '%')
print('Class ID:', class_id)
print('Inference Time:', inference_time, 'seconds')
print('Successful:', is_successful)

# %% Exercise 9 — E-commerce product
print('\nExercise 9 — E-commerce product')
product_id = 'PRD001'
product_name = 'Laptop'
price = 55000.50
quantity = 3
in_stock = True
discount = None
rating = 4.5
total_price = price * quantity
print('Product ID:', product_id)
print('Product Name:', product_name)
print('Price:', price)
print('Quantity:', quantity)
print('In Stock:', in_stock)
print('Discount:', discount)
print('Rating:', rating)
print('Total Price:', total_price)
# Production financial systems should use Decimal or integer paise.

# %% Exercise 10 — FORMX.AI fitness profile
print('\nExercise 10 — FORMX.AI fitness profile')
user_name = 'Alex'
age = 25
weight = 85.5
target_weight = 75.0
height = 175.5
fitness_goal = 'Weight Loss'
daily_calories = 2200
is_premium = False
workout_plan = None
weight_to_lose = weight - target_weight
print('User:', user_name)
print('Fitness Goal:', fitness_goal)
print('Current Weight:', weight, 'kg')
print('Target Weight:', target_weight, 'kg')
print('Weight to Lose:', weight_to_lose, 'kg')
print('Daily Calories:', daily_calories)
print('Premium User:', is_premium)
print('Workout Plan:', workout_plan)

# %% Exercise 11 — Swap variables
print('\nExercise 11 — Swap variables')
a = 10
b = 20
temp = a
a = b
b = temp
print('Using temporary variable:', a, b)
a = 10
b = 20
a, b = b, a
print('Using unpacking:', a, b)

# %% Exercise 12 — Boolean conversion
print('\nExercise 12 — Boolean conversion')
print(bool(0))       # False
print(bool(1))       # True
print(bool(-10))     # True
print(bool(''))      # False
print(bool('False')) # True: non-empty string
print(bool('0'))     # True
print(bool(None))    # False
print(bool(0.0))     # False
print(bool(' '))     # True
print(bool(100))     # True

# %% Exercise 13 — Type conversion and errors
print('\nExercise 13 — Type conversion and errors')
print(int('100'))
# print(int('10.5'))  # ValueError
print(float('10.5'))
print(int(99.99))
print(str(True))
# print(float('Python'))  # ValueError
print(int(True))
print(int(False))
# print(int(None))  # TypeError
print(int(float('25.75')))
# Invalid examples are commented out so the full script runs.
# Uncomment and test each separately to observe its error.
print('Corrected numeric conversion:', int(float('10.5')))
print('Valid float:', float('10.5'))
print('Truncation toward zero:', int(-99.99))
# Missing values should only become zero when requirements permit it.

# %% Exercise 14 — Variable references
print('\nExercise 14 — Variable references')
a = 100
b = a
a = 200
print(a)  # 200
print(b)  # 100
# Reassigning a does not change the object referenced by b.

# %% Exercise 15 — Data type debugging
print('\nExercise 15 — Data type debugging')
user_id = '1001'
age = '25'
salary = '50000.50'
is_active = 'False'
experience = 2.9
phone = 9876543210
bonus = None
user_id = int(user_id)
age = int(age)
salary = float(salary)
is_active = is_active == 'True'  # For known True/False strings only.
experience = int(experience)
phone = str(phone)
bonus = 0.0
print(user_id, type(user_id))
print(age, type(age))
print(salary, type(salary))
print(is_active, type(is_active))
print(experience, type(experience))
print(phone, type(phone))
print(bonus, type(bonus))
print(isinstance(user_id, int))
print(isinstance(age, int))
print(isinstance(salary, float))
print(isinstance(is_active, bool))
print(isinstance(experience, int))
print(isinstance(phone, str))
print(isinstance(bonus, float))
print('Boolean trap:', bool('False'))
# Validate input before conversion in production applications.

# %% Technical interview answer key
# 1. Python is dynamically typed.
# 2. type(10.0) is float.
# 3. bool('False') is True.
# 4. int(9.99) is 9.
# 5. user_name is a valid variable name.
# 6. type(None) is NoneType.
# 7. int('10.5') raises ValueError.
# 8. int(True) is 1.
# 9. Strings are immutable.
# 10. isinstance() checks type compatibility, including subclasses.
