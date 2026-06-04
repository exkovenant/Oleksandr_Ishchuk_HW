# task 1
def multiplication_table(number):
    multiplier = 1
    while True:
        result = number * multiplier
        if result > 25:
            break
        print(str(number) + "x" + str(multiplier) + "=" + str(result))
        multiplier += 1
multiplication_table(3)

# task 2
def sum_numbers(a, b):
    return a + b
result = sum_numbers(7, 17)
print(result)

# task 3
def average(numbers):
    return sum(numbers) / len(numbers)
my_list = [5, 25, 50, 100]
result = average(my_list)
print(result)

# task 4
def reverse_string(text):
    return text[::-1]
result = reverse_string("Stalker2")
print(result)

# task 5
def longest_word(words):
    return max(words, key=len)
my_list = ["mayhem", "kovenant", "satyricon"]
result = longest_word(my_list)
print(result)

# task 6
def find_substring(str1, str2):
    return str1.find(str2)
str1 = "Hello, world!"
str2 = "world"
print(find_substring(str1, str2))
str1 = "The quick brown fox jumps over the lazy dog"
str2 = "cat"
print(find_substring(str1, str2))

# task 7
black_sea = 436402
azov_sea = 37800
def calculate_total_area(black_sea_area, azov_sea_area):
    return black_sea_area + azov_sea_area

def calculate_area_difference(black_sea_area, azov_sea_area):
    return black_sea_area - azov_sea_area

def is_black_sea_larger(black_sea_area, azov_sea_area):
    return black_sea_area > azov_sea_area

def calculate_how_many_times_larger(black_sea_area, azov_sea_area):
    return black_sea_area / azov_sea_area

print(calculate_total_area(black_sea, azov_sea))
print(calculate_area_difference(black_sea, azov_sea))
print(is_black_sea_larger(black_sea, azov_sea))
print(calculate_how_many_times_larger(black_sea, azov_sea))

# task 8
monthly_payment = 1179
def calculate_total_months(years):
    return years * 12
result = calculate_total_months(1)
print(result)
def calculate_half_year_months():
    return 6
result = calculate_half_year_months()
print(result)
def calculate_total_payment_months(main_year_months, extra_months):
    return main_year_months + extra_months
year_months = 12
half_year_months = 6
result = calculate_total_payment_months(year_months, half_year_months)
print(result)
def calculate_computer_price(monthly_payment, total_months):
    return monthly_payment * total_months
monthly_payment = 1179
total_months = 18
result = calculate_computer_price(monthly_payment, total_months)
print(result)

# task 9
def calculate_first_warehouse(total_first_second, second_warehouse):
    return total_first_second - second_warehouse
second_warehouse = 98108
result = calculate_first_warehouse(250449, second_warehouse)
print(result)

def calculate_second_warehouse(total_all, total_first_second, total_second_third):
    return total_first_second + total_second_third - total_all
result = calculate_second_warehouse(375291, 250449, 222950)
print(result)

def calculate_third_warehouse(total_second_third, second_warehouse):
    return total_second_third - second_warehouse
second_warehouse = 98108
result = calculate_third_warehouse(222950, second_warehouse)
print(result)

def calculate_total_warehouses(first_warehouse, second_warehouse, third_warehouse):
    return first_warehouse + second_warehouse + third_warehouse
first_warehouse = 152341
second_warehouse = 98108
third_warehouse = 124842
result = calculate_total_warehouses(
    first_warehouse,
    second_warehouse,
    third_warehouse
)
print(result)

# task 10
def calculate_full_pages(total_photos, photos_per_page):
    return total_photos // photos_per_page
result = calculate_full_pages(232, 8)
print(result)

def calculate_remaining_photos(total_photos, photos_per_page):
    return total_photos % photos_per_page
result = calculate_remaining_photos(232, 8)
print(result)

def needs_extra_page(remaining_photos):
    return remaining_photos > 0
result = needs_extra_page(0)
print(result)

def calculate_total_pages(full_pages, extra_page_needed):
    if extra_page_needed:
        return full_pages + 1
    return full_pages
full_pages = 29
extra_page_needed = False
result = calculate_total_pages(full_pages, extra_page_needed)
print(result)