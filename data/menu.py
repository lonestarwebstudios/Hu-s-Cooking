"""Menu data for Hu's Cooking. Edit prices and dishes here, then run: python3 build.py

Sources: all-day menu PDF ("Sept. 2026 Edition"), lunch special PDF, drinks PDF
and catering page on huscooking.com, retrieved 2026-12-30.
Row format: Chinese name | English name | ingredients | price | chili marks (0-3) | 1 = lists peppercorn
"""

def rows(block):
    out = []
    for line in block.strip().splitlines():
        zh, en, desc, price, heat, numb = [c.strip() for c in line.split("|")]
        out.append(dict(zh=zh, en=en, desc=desc, price=price, heat=int(heat), numb=numb == "1"))
    return out

MENU = [
("noodles", "Noodles, dumplings & snacks", "小吃", rows("""
担担面|Dan Dan Noodles|Noodles, sesame paste, spicy chili oil, green onion, peanuts, fermented mustard, pork|9.5|1|1
葱油饼|Scallion Pancake|Green onion|5|0|0
川味牛肉面|Braised Beef Noodle Soup|Beef, noodles, red chili oil, green onion, cilantro|13.5|2|1
牛腩米粉|Beef Flank Rice Noodle Soup|Beef flank, rice noodles, celery, cilantro, red chili oil|13.5|2|1
糖醋小排|Sweet and Sour Short Ribs|Pork rib, sugar, vinegar, sesame seed|14.5|0|0
红油抄手|Red Chili Oil Wontons|Pork, ginger, flour, red chili oil, green onion|11.5|2|0
蒸荤饺(煎)|Pork Dumplings, pan-fried or steamed|Pork, cabbage, ginger, onion, soy sauce, sesame oil|11.5|0|0
蒸素饺(煎)|Vegetable Dumplings, pan-fried or steamed|Bok choy, mushroom, vermicelli, soy sauce, peanut oil, sesame oil|10.5|0|0
虾春卷|Shrimp Egg Roll (3)|Shrimp, pork, onion, green onion|5.5|0|0
春卷|Vegetable Egg Roll (4)|Cabbage, onion, mushroom, vermicelli, carrot|4.5|0|0
卤肉饭(加1/2蛋)|Braised Pork with 1/2 Egg on Rice|Pork, egg, rice, garlic, shallots, dried shrimp|9.5|0|0
""")),
("appetizers", "Appetizers & salads", "开胃菜", rows("""
爽口云儿|Savory Black Wood-Ear Mushroom|Black wood-ear mushroom, cilantro, garlic|9|3|0
夫妻肺片|Mr. & Mrs. Smith|Beef, beef tripe, beef tendon, cilantro, peanuts, garlic, red chili oil|13.5|3|1
伤心凉粉|Clear Noodles with Red Chili Pepper Sauce|Clear noodles, chili pepper, vinegar, garlic, green onion|8.5|1|0
拍黄瓜|Chilled Cucumber with Garlic|Cucumber, sugar, vinegar, garlic, chili pepper, green onion|9.5|1|0
""")),
("chef", "Chef specials", "厨师推荐", rows("""
南京老鸭汤|Duck Soup with Bamboo Shoots|Duck, ham, bamboo shoots|20|0|0
招牌豆花牛柳|Beef Tenderloin with Soft Tofu|Beef, soft tofu, enoki mushroom, Chinese lettuce, chili pepper, cilantro|20.5|3|0
鱼香滑肉(配饼5个)|Beef in Garlic Sauce, with 5 buns|Beef, celery, green onion. 2 extra buns for $1|20.5|1|0
蓉城冰糖鸭(半只)|Sweet-Skinned Duck (half)|Duck, crystal sugar, chili dipping sauce. Served at room temperature|24|0|0
海鲜麻辣烫|Hu's Seafood Hot Pot|Shrimp, quail eggs, squid, black wood-ear mushroom, vermicelli, cilantro|23|3|1
豆瓣鲈鱼|Braised Bass with Chili Bean Sauce (whole fish)|Bass, chili bean sauce|40|2|0
豆瓣游水吳鍋魚|Braised Tilapia with Chili Bean Sauce (whole fish)||40|2|0
红烧狮子头|Giant Meatballs with Cabbage|Pork, cabbage, water chestnut|17.5|0|0
客家小炒|Hakka Stir-Fried Special|Pork, dried squid, celery, bean curd|19|0|0
咸酥三样|Popcorn Chicken and Vegetables|Chicken, mushroom, string beans, basil|18.5|0|0
干烧牛筋|Braised Beef Tendon|Beef tendon, green onion, bell pepper|19|0|0
""")),
("drypot", "Dry pot", "干锅系列", rows("""
干锅排骨虾|Pork Ribs and Shrimp Pot|Pork ribs, shrimp, lotus root, potato, vegetables, cilantro|21|3|1
干锅鸡翅|Chicken Wing Pot|Chicken wings, lotus root, potato, vegetables, chili pepper, cilantro|18.5|3|1
干锅八爪鱼|Squid Pot|Squid, celery, green and red chili pepper, cilantro|22|3|1
干锅花菜|Cauliflower Pot|Cauliflower, pork, chili pepper, cilantro|16.5|2|1
干锅猪脚牛筋虾|Pork Feet, Beef Tendon and Shrimp Pot|Pork feet, beef tendon, shrimp, lotus root, potato, vegetables, cilantro|23|3|1
""")),
("fish", "Fish", "鱼", rows("""
仔姜鱼|Flounder with Ginger|Flounder, bean paste, ginger, chili pepper|19|2|1
清蒸鲈鱼|Fresh Steamed Bass (whole fish)|Bass, green onion, ginger|40|0|0
酸菜鱼|Flounder with Pickled Cabbage|Flounder, pickled cabbage, chili pepper, cilantro|19|3|1
豆花鱼|Flounder with Soft Tofu|Flounder, tofu, bean paste, chili pepper, cilantro|19|2|1
藤椒鱼|Flounder with Rattan Pepper|Flounder, rattan pepper, enoki mushroom, cilantro|19|2|1
麻辣水煮鱼|Poached Fish Filets in Szechuan Hot Chili Oil|Flounder, chili pepper, bean sprouts, lettuce, cilantro|19|3|1
香辣鱼丁|Spicy Fish Bites (fried)|Flounder, dried chili pepper|19|2|1
""")),
("beef", "Beef", "牛肉", rows("""
芥兰牛|Beef with Broccoli|Beef, broccoli|18|0|0
蒙古牛|Mongolian Beef|Beef, onions, dried chili pepper|18|1|0
陈皮牛|Orange Beef|Beef, orange peel|18|0|0
青椒牛|Bell Pepper Beef|Beef, bell pepper|18|0|0
金汤肥牛|Beef Slices in Golden Hot Bowl|Beef, chili pepper, enoki and black wood-ear mushroom, vermicelli, cilantro|21|3|1
水煮牛|Sliced Beef in Szechuan Hot Chili Oil|Beef, black wood-ear mushroom, bean sprout, celery, cilantro|20|3|1
四川小炒牛|Szechuan Sautéed Beef|Beef, celery, chili pepper, cilantro|18|3|0
酸豆角牛肉粒|Beef Cubes with Pickled String Beans|Beef, pickled string bean|22|1|0
黑椒牛肉粒|Black Pepper Beef Cubes|Beef, black pepper|22|1|0
爆炒牛肚|Stir-Fried Beef Tripe|Beef tripe, green onion, celery, bell pepper|18|3|0
尖椒牛|Jalapeño Pepper Beef|Beef, jalapeño pepper|18|2|0
""")),
("pork", "Pork", "猪肉", rows("""
水煮肉片|Sliced Pork in Szechuan Hot Chili Oil|Pork, bean sprout, celery, Chinese lettuce, cilantro|19|3|1
五更肠旺|Pork Blood & Intestine Pot|Pork intestine, pork blood, green onion|18.5|1|0
四川毛血旺|Spicy Pork Blood, Beef and Tripe Stew|Pork blood, pork intestine, beef, tripe, celery, bean sprout, cilantro|19|3|1
回锅肉|Twice Cooked Pork|Pork belly, chili pepper|18.5|1|0
青椒肉丝|Shredded Pork with Green Pepper|Pork belly, bell pepper|18.5|1|0
酱肉丝(配饼5个)|Shredded Pork, with 5 buns|Pork, sweet paste, minced green onion. 2 extra buns for $1|18.5|0|0
小炒肉|Sautéed Pork with Red Pepper|Pork belly, chili pepper, jalapeño, green pepper|18.5|2|0
鱼香肉丝|Shredded Pork in Garlic Sauce|Pork, black wood-ear mushroom, bamboo shoot|18.5|1|0
梅菜扣肉(配饼5个)|Braised Pork with Szechuan Pickles, with 5 buns|Pork belly, Szechuan pickles. 2 extra buns for $1|18.5|0|0
干煸肥肠|Fried Intestine with Chili Pepper|Pork intestine, chili pepper|17.5|3|1
蒜香排骨|Garlic Pork Ribs with Onion (fried)|Pork rib, onion, garlic, bell pepper|19|0|0
榨菜肉丝炒豆干|Shredded Pork, Bean Curd and Pickled Mustard||18.5|0|0
胡家小炒|Sautéed Pork with Egg & Pepper|Pork belly, egg, peppers, green onion, ginger, garlic|18.5|2|0
麻婆豆腐肥肠|Mapo Tofu with Intestine|Pork, pork intestine, tofu, bean paste, green onion|18.5|2|1
台湾香肠炒蒜苗|Stir-Fried Taiwanese Sausage with Leek|Sausage, leeks|17.5|0|0
""")),
("lamb", "Lamb", "羊肉", rows("""
四川小炒羊|Szechuan Sautéed Lamb|Lamb, celery, chili pepper, cilantro|19.5|2|0
孜然羊|Sautéed Lamb with Cumin|Lamb, cumin, celery|19.5|2|0
麻辣薄荷煻锅羊|Spicy Shabu-Shabu Lamb with Spearmint|Lamb, red chili pepper, bean sprout, spearmint, cilantro|21|3|1
""")),
("chicken", "Chicken", "鸡肉", rows("""
左宗鸡|General Tso's Chicken|Chicken, broccoli, dried chili pepper|17|1|0
陈皮鸡|Orange Chicken|Chicken, orange peel|17|0|0
芝麻鸡|Sesame Chicken|Chicken, sesame seeds|17|0|0
宫保鸡|Kung Pao Chicken|Chicken, peanuts, green onions, dried chili pepper|17|1|0
辣子鸡|Spicy Chicken (fried)|Chicken, onions, dried chili pepper|17|2|1
蒙古鸡|Mongolian Chicken|Chicken, onions, green onions, dried chili pepper|17|1|0
小炒藤椒鸡|Sautéed Chicken with Rattan Pepper|Chicken, chili pepper|18.5|3|1
芥蓝鸡|Chicken with Broccoli|Chicken, broccoli, carrots|17|0|0
""")),
("shrimp", "Shrimp", "虾", rows("""
芥兰虾|Shrimp with Broccoli||19.5|0|0
鱼香虾|Shrimp in Garlic Sauce||19.5|1|0
左宗虾|General Tso's Shrimp||19.5|1|0
香辣虾|Spicy Shrimp (fried)|Shrimp, dried chili pepper|19.5|2|1
泰式咖哩虾|Thai Curry Shrimp|Shrimp, curry, broccoli, cabbage|19.5|2|0
椒盐虾|Salted Pepper Shrimp with Onion|Shrimp, onion, bell pepper|19.5|0|0
凤梨虾球|Stir-Fried Shrimp with Pineapple|Shrimp, pineapple, mayonnaise, broccoli|19.5|0|0
核桃虾球|Stir-Fried Shrimp with Walnut|Shrimp, walnut, mayonnaise, broccoli|19.5|0|0
""")),
("threecups", "Three cups", "三杯系列", rows("""
三杯鸡|Three Cups Chicken|Chicken, garlic, ginger, basil, sesame oil|17|1|0
三杯豆腐|Three Cups Tofu|Tofu, garlic, ginger, basil, sesame oil|14|1|0
三杯杏包菇|Three Cups Mushroom|Mushroom, garlic, ginger, basil, sesame oil|14|1|0
""")),
("tofu", "Tofu", "豆腐类", rows("""
麻婆豆腐|Mapo Tofu|Pork, tofu, bean paste, green onion|15|1|1
金沙豆腐|Tofu with Salted Egg|Japanese tofu, peas, carrots, shrimp, salted egg yolk|18.5|0|0
家常豆腐|Home Style Tofu|Tofu, black wood-ear mushroom, garlic|14.5|1|0
海鲜玉子豆腐|Stir-Fried Seafood with Japanese Tofu|Japanese tofu, shrimp, fish|18.5|0|0
""")),
("vegetables", "Vegetables", "时令蔬菜", rows("""
清炒清江菜|Stir-Fried Bok Choy||13.5|0|0
酸辣土豆丝|Sour & Spicy Shredded Potato|Potato, chili pepper|13.5|1|0
炝炒莲白|Stir-Fried Cabbage|Cabbage, red chili pepper|13.5|1|1
干煸四季豆|Stir-Fried String Beans||13.5|0|0
鱼香茄子|Eggplants in Garlic Sauce (no meat)||13.5|1|0
小炒茄子|Stir-Fried Eggplants||13.5|1|0
蒜蓉豆苗|Pea Shoots with Garlic (seasonal)||17|0|0
粉丝包菜|Vermicelli with Cabbage||14|1|0
金沙玉米|Corn and Salted Egg Yolk||13.5|0|0
番茄炒蛋|Scrambled Eggs with Tomato||13.5|0|0
木耳炒莴笋|Black Wood-Ear Mushroom and Stem Lettuce|Black wood-ear mushroom, stem lettuce, garlic|13.5|0|0
茄角双烩|Stir-Fried Eggplant and String Beans|Eggplant, string beans|13.5|0|0
清炒藕片|Sautéed Lotus Root||15|0|0
""")),
("rice", "Fried rice & noodles", "炒饭炒面", rows("""
鸡炒饭|Chicken Fried Rice|Chicken, peas, carrots, egg, green onion|14|0|0
牛炒饭|Beef Fried Rice|Beef, green onion, peas, carrots, egg|14|0|0
虾炒饭|Shrimp Fried Rice|Shrimp, green onion, peas, carrots, egg|15|0|0
什锦炒饭|House Combination Fried Rice|Chicken, shrimp, beef, green onion, peas, carrots, egg|16|0|0
台湾香肠炒饭|Taiwanese Sausage Fried Rice|Sausage, egg, peas, carrots, green onion|14|0|0
泡菜猪肉炒饭|Pork Fried Rice with Kimchi|Pork, Korean pickled cabbage|15|1|0
蔬菜炒饭|Vegetable Fried Rice|Vegetables, peas, carrots, egg, green onion|13|0|0
鸡炒面|Chicken Fried Noodles|Chicken, green onion, cabbage|14|0|0
牛炒面|Beef Fried Noodles|Beef, green onion, cabbage|14|0|0
虾炒面|Shrimp Fried Noodles|Shrimp, green onion, cabbage|15|0|0
什锦炒面|House Combination Fried Noodles|Chicken, shrimp, beef, green onion, cabbage|16|0|0
蔬菜炒面|Vegetable Fried Noodles|Vegetables, green onion, cabbage|13|0|0
新加坡炒米粉|Singapore Stir-Fried Rice Noodle|Shrimp, shredded pork, cabbage, onion, curry, rice noodle, egg|15|1|0
炒米粉|Fried Rice Noodle|Cabbage, onion, rice noodle, egg, pork, shrimp, mushroom, dried shrimp|15|0|0
""")),
("ricecake", "Rice cake", "年糕系列", rows("""
白菜肉丝炒年糕|Stir-Fried Rice Cake with Shredded Pork|Pork, rice cake, dried shrimp|15|0|0
泡菜肉丝炒年糕|Shredded Pork Rice Cake with Kimchi|Pork, rice cake, Korean pickled cabbage|15|1|0
""")),
("soup", "Soup", "汤类", rows("""
紫菜蛋花汤|Seaweed Egg Drop Soup|Seaweed, egg|12.5|0|0
白菜豆腐汤|Napa Cabbage & Tofu Soup|Napa cabbage, tofu, green onion|12.5|0|0
西湖牛肉羹|Minced Beef Soup|Beef, mushroom, egg, cilantro|18|0|0
酸辣汤|Hot and Sour Soup|Tofu, black wood-ear mushroom, egg. Small $3|12.5|1|0
蛋花汤|Egg Drop Soup|Egg, corn. Small $3|12.5|0|0
""")),
("drinks", "Drinks & desserts", "饮料甜点", rows("""
|Fresh Watermelon Juice||7|0|0
|Fresh Squeezed Orange Juice||9|0|0
|Hu's Golden Juice|Orange and mango|9|0|0
綠豆沙|Green Bean Smoothie|Glass $5, bottle $12|5|0|0
奶茶|Milk Tea|With organic milk|5|0|0
波霸奶茶|Milk Tea with Boba|With organic milk|5.5|0|0
抹茶豆奶|Matcha Soy Milk Tea|With boba $5.50|5|0|0
|Coke, Diet Coke, Sprite, Dr Pepper, Iced Tea||2.5|0|0
|Hot Tea||6|0|0
|Mango Cake||9|0|0
|Vanilla Crème Brûlée||11|0|0
|Basque Burnt Cheesecake|Vanilla or blueberry|11|0|0
|Ice Cream|Mango, vanilla or chocolate. 2 scoops $5|3|0|0
芝麻球|Sesame Balls||5.5|0|0
""")),
("beer", "Beer & wine", "酒水", rows("""
|Soju|Flavors vary|10.99|0|0
|White Haven Sauvignon Blanc, New Zealand|Bottle $35|10|0|0
|Rodney Strong Chardonnay, Chalk Hill|Bottle $35|10|0|0
|Louis M. Martini Cabernet Sauvignon, Sonoma|Bottle $35|10|0|0
|Meiomi Pinot Noir, California|Bottle $35|10|0|0
|Meiomi Rosé, California|Bottle $35|10|0|0
|La Marca Prosecco, Italy|Bottle $35|10|0|0
|Tsingtao, Kirin Ichiban, Taiwan Beer||7|0|0
|Heineken, Corona, Modelo, Shiner Bock, Bud Light||5|0|0
|BYOB opening fee|Wine $10, beer $3|3|0|0
""")),
]

# Lunch special: Monday to Friday except holidays, $13.99. (name, Chinese, chili marks)
LUNCH = {
 "Chicken": [("Three Cups Chicken","三杯鸡",1),("Mongolian Chicken","蒙古鸡",0),("Spicy Fried Chicken Bites","辣子鸡",2),("Sautéed Chicken with Cucumber","黄瓜鸡丁",2),("Sesame Chicken","芝麻鸡",0),("General Tso's Chicken","左宗鸡",0),("Sautéed Pickled Pepper Chicken","泡椒鸡丁",2),("Kung Pao Chicken","宮保鸡",2),("Orange Chicken","陈皮鸡",0)],
 "Beef": [("Beef with Broccoli","芥兰牛",0),("Orange Beef","陈皮牛",0),("Mongolian Beef","蒙古牛",0),("Jalapeño Pepper Beef","尖椒牛",2)],
 "Pork": [("Twice Cooked Pork","回锅肉",1),("Shredded Pork with 2 buns (no fried rice)","酱肉丝配饼",0)],
 "Shrimp": [("Soft Tofu with Shrimp","虾仁豆腐",0),("Shrimp with Scrambled Eggs","虾仁炒蛋",0),("Spicy Fried Shrimp","麻辣虾",1)],
 "Vegetarian": [("Eggplants in Garlic Sauce","鱼香茄子",0),("Three Cups Tofu","三杯豆腐",1)],
}

CATERING = [
 ("Appetizers & salad", [("Vegetable Egg Rolls","40 pieces, serves 10","43.20"),("Pan-Fried Pork Dumplings","40 pieces, serves 10","62.10"),("Chilled Cucumber with Garlic","serves 6-7","48.60")]),
 ("Chicken", [("General Tso's Chicken","serves 6-7","89.10"),("Mongolian Chicken","serves 6-7","89.10"),("Three Cup Chicken","serves 6-7","89.10"),("Spicy Chicken Bites","serves 6-7","89.10")]),
 ("Beef & pork", [("Mongolian Beef","serves 6-7","94.50"),("Beef with Broccoli","serves 6-7","94.50"),("Orange Beef","serves 6-7","94.50"),("Twice Cooked Pork","serves 6-7","91.80"),("Shredded Pork with Green Pepper","serves 6-7","91.80")]),
 ("Vegetarian", [("Stir-Fried String Beans","serves 6-7","67.50"),("Stir-Fried Bok Choy with Garlic","serves 6-7","67.50"),("Three Cups Tofu","serves 6-7","70.20"),("Home-Style Tofu","serves 6-7","72.90"),("Eggplants with Garlic Sauce","serves 6-7","67.50")]),
 ("Fried rice & noodles", [("House Combination Fried Rice","chicken, beef, shrimp; serves 6-7","72.50"),("House Combination Fried Noodles","chicken, beef, shrimp; serves 6-7","83.70"),("Vegetable Fried Rice","serves 6-7","67.50"),("Vegetable Fried Noodles","serves 6-7","67.50")]),
]

# Dishes with a photo of their own. Key = English name above, value = image stem in assets/img.
# Only add a photo when it is certain which dish it shows.
PHOTOS = {
 "Dan Dan Noodles":"dandan", "Red Chili Oil Wontons":"wontons", "Mapo Tofu":"mapo",
 "Eggplants in Garlic Sauce (no meat)":"eggplant", "Corn and Salted Egg Yolk":"corn",
 "Spicy Fish Bites (fried)":"fish-bites", "Sweet-Skinned Duck (half)":"duck",
 "General Tso's Chicken":"tso", "Sautéed Chicken with Rattan Pepper":"rattan-chicken",
}

# The six photo cards under the opening picture.
START = ["Spicy Fish Bites (fried)", "Mapo Tofu", "Dan Dan Noodles", "Red Chili Oil Wontons",
         "Eggplants in Garlic Sauce (no meat)", "Sweet-Skinned Duck (half)"]

# Spice picker: four levels, three dishes each. Prices and links come from MENU.
SPICE = [
 ["Corn and Salted Egg Yolk", "Sweet-Skinned Duck (half)", "Scallion Pancake"],
 ["Eggplants in Garlic Sauce (no meat)", "Mapo Tofu", "Dan Dan Noodles"],
 ["Spicy Fish Bites (fried)", "Sautéed Lamb with Cumin", "Red Chili Oil Wontons"],
 ["Chicken Wing Pot", "Poached Fish Filets in Szechuan Hot Chili Oil", "Spicy Shabu-Shabu Lamb with Spearmint"],
]
