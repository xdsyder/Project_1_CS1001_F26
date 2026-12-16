"""CSC 1001 - Programming Assignment 1.

Student starter file. Implement the eight required functions below.
The provided data types live in data.py; do not edit data.py.

For EVERY function, replace the TODO documentation with a short comment
explaining its purpose, input(s), and output. You may write helper functions.
"""

import data


# Part 1: vowel_count
def vowel_count(text: str) -> int:
    # this function counts the vowels in a string input, and returns the number of vowels in that string
    vowelCount = 0
    lowercaseString = text.lower() #makes string lowercase because its easier lol
    for letter in lowercaseString:
        if letter in "aeiou":
            vowelCount +=1
    return vowelCount


# Part 2: short_lists
def short_lists(items: list[list[int]]) -> list[list[int]]:
    #this function finds the lists in a list that only contain 2 integers, and returns those lists
    short = []
    for item in items:
        if len(item) == 2: # if list contains 2 integers add it to new list
            short.append(item)
    return short # return new list



# Part 3: ascending_pairs
def ascending_pairs(items: list[list[int]]) -> list[list[int]]:
    #this function takes a list of integer lists and returns the list with pairs sorted into ascending order
    newList = []
    for item in items:
        if len(item) == 2: #checks if list = a pair
            if item[0] > item[1]: # if first number is greater than second number, append second item first
                newList.append([item[1], item[0]])
            else: 
                newList.append([item[0], item[1]])
        else:
            newList.append(item) # if list isnt a pair append it 
    return newList #returns the new list with pairs readjusted 


# Part 4: add_prices
def add_prices(first: data.Price, second: data.Price) -> data.Price:
    #this function adds the prices of two items and returns the sum
    dollars = first.dollars + second.dollars
    cents = first.cents + second.cents
    if cents >= 100: 
        dollars += 1
        cents -= 100
    return data.Price(dollars, cents)



# Part 5: rectangle_area
def rectangle_area(rectangle: data.Rectangle) -> float:
    #this function finds the area of a recetangle and returns the area
    width = rectangle.bottom_right.x - rectangle.top_left.x
    length = rectangle.top_left.y - rectangle.bottom_right.y
    return width*length


# Part 6: books_by_author
def books_by_author(author: str, books: list[data.Book]) -> list[data.Book]:
    #returns all the books made by a certain author, function takes the author and books
    list = []
    for book in books:
        if author in book.authors: 
            list.append(book)
    return list


# Part 7: circle_bound
def circle_bound(rectangle: data.Rectangle) -> data.Circle:
    #this function takes a rectangle and returns the smallest circle that encapsulates the rectangle
    center_x = (rectangle.top_left.x +  rectangle.bottom_right.x) / 2
    center_y = (rectangle.top_left.y + rectangle.bottom_right.y) / 2
    width = (rectangle.bottom_right.x - rectangle.top_left.x) 
    height = (rectangle.top_left.y - rectangle.bottom_right.y) 

    radius = ((width * width + height * height) ** .5) / 2
    center = data.Point(center_x, center_y)

    return data.Circle(center, radius)


# Part 8: below_pay_average
def below_pay_average(employees: list[data.Employee]) -> list[str]:
    #function finds the average pay rate of employees, then returns the employees that are below that pay average
    if len(employees) == 0: 
        return []

    totalPay = 0
    for employee in employees: 
        totalPay += employee.pay_rate
        averagePay = totalPay / len(employees)

    names = []
    for employee in employees:
        if employee.pay_rate < averagePay: 
            names.append(employee.name)
    return names
