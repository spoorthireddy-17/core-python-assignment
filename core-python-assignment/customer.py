def f_percentage(ratings):
    if not ratings:
        return "No ratings "
    
    positive_count = sum(1 for r in ratings if r >= 4)
    percentage = (positive_count / len(ratings)) * 100
    return round(percentage, 2)

ratings = []
n = int(input("Enter number of customer ratings: "))

for i in range(n):
    rating = int(input(f"Enter rating {i+1} (1-5): "))
    if 1 <= rating <= 5:
        ratings.append(rating)
    else:
        print(" Invalid rating!(Please enter b/w 1 and 5)")
        rating = int(input(f"Re-enter rating {i+1} (1-5): "))
        ratings.append(rating)

res = f_percentage(ratings)
if isinstance(res, str):
    print(res)
else:
    print(f"Positive Feedback: {res}%")