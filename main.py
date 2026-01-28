# Made by Kasra Tookallo in the year 2025
# Cinema survey processor: counts and ranks genres by popularity
# Assumptions: clean input, each participant selects exactly 3 genres from the official list.

OFFICIAL_GENRES = ['Horror', 'Romance', 'Comedy', 'History', 'Adventure', 'Action']

def main():
    # Read total number of participants
    n = int(input().strip())

    # Initialize counts for all official genres to 0
    counts = {genre: 0 for genre in OFFICIAL_GENRES}

    # Read each participant line: "<name> <genre1> <genre2> <genre3>"
    for i in range(n):
        parts = input().strip().split()
        # parts[0] is the participant name; next three are genres
        g1, g2, g3 = parts[1], parts[2], parts[3]
        counts[g1] += 1
        counts[g2] += 1
        counts[g3] += 1

    # Sort by count desc, then genre name asc
    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))

    # Print results in the required format
    for genre, c in ranked:
        print(f"{genre} : {c}")

if __name__ == "__main__":
    main()

"""
در یک نظرسنجی از افراد علاقه‌مند به تماشای فیلم، درخواست شد تا 3 تا از ژانرهای مورد علاقه‌ی خود را بنویسند. 6 ژانر مختلف برای انتخاب به آن‌ها داده شده است که شامل:ه
Horror, Romance, Comedy, History , Adventure , Action
برنامه ایبنویسید که تعداد افراد را بگیرد سپس اسم هر فرد را با ژانرهای مورد علاقش بگیرد و اسم هر ژانر و تعداد افراد علاقه‌مند به آن ژانر را به ترتیب از بیشترین علاقه‌مندی در خروجی چاپ کند. ( در صورتی که میزان علاقه‌مندی در ژانرهای مختلف یکسان شد، به ترتیب الفبای انگلیسی در خروجی چاپ کنید.) در صورتی که ژانری انتخاب نشد، مقدار آن را صفر در نظر بگیرید و در خروجی اسم و عدد 0 را چاپ کنید
input the following string::

4
hossein Horror Romance Comedy
mohsen Horror Action Comedy
mina Adventure Action History
sajjad Romance History Action
"""