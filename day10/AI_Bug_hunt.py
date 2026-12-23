def get_average_rating(ratings =[float]) -> float:
    try:
        total = sum(ratings)
        if len(ratings) == 0:
            raise ZeroDivisionError
        else:
            average = total/len(ratings)
            return round(average,2)

    except ZeroDivisionError:
        return "nothing to print as it is a zero division error!"
    except TypeError:
        return "No string is allowed!"

print(get_average_rating([10, 22, 30]))
print(get_average_rating([0, 0, 0]))
print(get_average_rating([5, -5]))
print(get_average_rating(["10"]))
print(get_average_rating([]))