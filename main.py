import random

# Represents the player character with basic stats, reflecting resource-constrained development.
player = {
    "name": "Kahraman", # Turkish for Hero
    "health": 100,
    "courage": 50,
    "inventory": []
}

def print_slow(text):
    """Simulates a slow print for narrative effect, common in text RPGs for immersion.
    For a real game, you might add time.sleep(0.05) here, but for a quick example,
    we'll just print directly to keep it simple and fast."""
    print(text)

def start_game():
    print_slow("Tiny RPG Studio sunar: Ormanın Fısıltısı") # Tiny RPG Studio presents: Whisper of the Forest
    print_slow("---------------------------------------")
    player["name"] = input("Adın ne, cesur gezgin? ").strip() # What's your name, brave traveler?
    if not player["name"]:
        player["name"] = "Kahraman"
    print_slow(f"Hoş geldin, {player['name']}! Küçük bir ormanda kayboldun.") # Welcome, {name}! You are lost in a small forest.
    print_slow("Etraf sessiz, sadece rüzgarın yapraklarla dansı duyuluyor.") # The surroundings are silent, only the wind dancing with leaves is heard.
    print_slow("Ancak uzaktan garip bir fısıltı duyduğunu sanıyorsun...") # But you think you hear a strange whisper from afar...
    print_slow("")
    first_choice()

def first_choice():
    print_slow("Ne yapacaksın?") # What will you do?
    print_slow("1. Fısıltının geldiği yöne doğru git.") # 1. Go towards the whisper.
    print_slow("2. Fısıltıyı görmezden gel ve yoluna devam et.") # 2. Ignore the whisper and continue your way.
    choice = input("> ").strip()

    if choice == '1':
        investigate_whisper()
    elif choice == '2':
        ignore_whisper()
    else:
        print_slow("Anlamadım. Lütfen 1 veya 2 yaz.") # I didn't understand. Please type 1 or 2.
        first_choice()

def investigate_whisper():
    print_slow("Fısıltının peşinden gittin. Ağaçların arasından geçtikçe ses daha da belirginleşiyor.") # You followed the whisper. As you pass through the trees, the sound becomes clearer.
    print_slow("Küçük, parlayan bir çalılığın önünde durdun. Yaprakları sanki sana bir şeyler anlatmaya çalışıyor.") # You stopped in front of a small, glowing shrub. Its leaves seem to be trying to tell you something.
    print_slow("Bu sıradan bir çalı değil. Sanki canlı gibi...") # This is no ordinary shrub. It's as if it's alive...
    print_slow("")
    shrub_encounter()

def ignore_whisper():
    print_slow("Fısıltıyı görmezden geldin ve yoluna devam ettin.") # You ignored the whisper and continued your way.
    print_slow("Bir süre sonra ormanın derinliklerine doğru ilerledin ve huzurlu bir açıklığa ulaştın.") # After a while, you ventured deeper into the forest and reached a peaceful clearing.
    print_slow("Güneş batarken, bu küçük maceranın tatlı yorgunluğuyla kamp kurdun.") # As the sun set, you set up camp with the sweet fatigue of this small adventure.
    print_slow(f"Tebrikler, {player['name']}! Güvenli bir yere ulaştın. Hikayenin sonu.") # Congratulations, {name}! You reached a safe place. End of story.
    end_game()

def shrub_encounter():
    print_slow("Çalıya ne yapacaksın?") # What will you do to the shrub?
    print_slow("1. Çalıyla konuşmaya çalış.") # 1. Try to talk to the shrub.
    print_slow("2. Çalıyı kesmeye çalış.") # 2. Try to cut the shrub.
    choice = input("> ").strip()

    if choice == '1':
        talk_to_shrub()
    elif choice == '2':
        cut_shrub()
    else:
        print_slow("Anlamadım. Lütfen 1 veya 2 yaz.")
        shrub_encounter()

def talk_to_shrub():
    print_slow(f"Cesaretini topladın ve çalıya yaklaştın, '{player['name']} burada, ne istiyorsun?' diye sordun.") # You gathered your courage and approached the shrub, asking, '{name} is here, what do you want?'
    # This is an example of a simple stat check, a core RPG mechanic, fitting a 'Tiny RPG Studio' focus on mechanics over graphics.
    if player["courage"] >= 40:
        print_slow("Çalı fısıltısını artırdı ve sana eski bir bilmece söyledi:") # The shrub increased its whisper and told you an ancient riddle:
        print_slow("'Her şeyi yutar, her şeyi tüketir, tüm kuşları, hayvanları, ağaçları, çiçekleri. Demiri ısırır, çeliği çiğner, sert kayaları öğütür, kralları öldürür, şehirleri yıkar, yüksek dağları devirir.'") # Riddle from The Hobbit
        print_slow("Cevap ne?") # What is the answer?
        riddle_answer = input("> ").strip().lower()
        if "zaman" in riddle_answer or "time" in riddle_answer: # Turkish for 'time'
            print_slow("Çalı sessizleşti ve parlak bir tohum düşürdü. 'Bilgelik ödülün olsun,' diye fısıldadı.") # The shrub fell silent and dropped a glowing seed. 'Let wisdom be your reward,' it whispered.
            player["inventory"].append("Parlayan Tohum") # Adding an item, another simple RPG mechanic for progression.
            print_slow(f"Envanterine 'Parlayan Tohum' eklendi. Cesaretin arttı! ({player['courage']} -> {player['courage'] + 10})")
            player["courage"] += 10
            print_slow("Bu garip karşılaşmadan sonra ormanda yoluna devam ettin.")
            end_game()
        else:
            print_slow("Çalı hayal kırıklığıyla fısıldadı: 'Yanlış cevap. Belki başka zaman...'") # The shrub whispered with disappointment: 'Wrong answer. Perhaps another time...'
            print_slow("Çalı aniden soldu ve sen de yoluna devam ettin, biraz üzgün.")
            player["courage"] -= 5 # Consequence of failure, simple game design.
            end_game()
    else:
        print_slow("Cesaretin yetersizdi. Çalıdan gelen fısıltılar seni korkuttu ve geri çekildin.") # Your courage was insufficient. The whispers from the shrub scared you and you retreated.
        player["health"] -= 10 # Consequence of low stat, simple combat/challenge.
        print_slow(f"Sağlığın azaldı ({player['health']}). Hızla ormandan uzaklaştın.")
        if player["health"] <= 0:
            print_slow("Yorgunluktan ve korkudan bayıldın. Bu küçük macera burada sona erdi.")
            end_game(True)
        else:
            end_game()

def cut_shrub():
    print_slow("Çalıyı kesmeye çalıştın. Ancak yaprakları jilet gibi keskinmiş!") # You tried to cut the shrub. But its leaves were razor-sharp!
    damage = random.randint(15, 30)
    player["health"] -= damage # Direct consequence, simple combat.
    print_slow(f"Çalı sana zarar verdi! {damage} can kaybettin. Kalan canın: {player['health']}")
    if player["health"] <= 0:
        print_slow("Çalı seni yendi. Bu küçük macera burada sona erdi.")
        end_game(True)
    else:
        print_slow("Acı içinde geri çekildin. Bu çalıyla başa çıkmak zor olacak gibi.")
        print_slow("Ormanda başka bir yol aramaya karar verdin.")
        end_game()

def end_game(is_dead=False):
    print_slow("---------------------------------------")
    if is_dead:
        print_slow(f"{player['name']}, maceran burada sona erdi. Daha sonra tekrar dene!") # Your adventure ends here. Try again later!
    else:
        print_slow(f"{player['name']}, maceran sona erdi. Teşekkürler!") # Your adventure ends. Thanks!
    print_slow("Son Durum:") # Final Status:
    print_slow(f"Can: {player['health']}")
    print_slow(f"Cesaret: {player['courage']}")
    print_slow(f"Envanter: {', '.join(player['inventory']) if player['inventory'] else 'Boş'}") # Inventory: Empty
    print_slow("---------------------------------------")
    print_slow("Tiny RPG Studio'dan sevgilerle!") # With love from Tiny RPG Studio!
    exit()

if __name__ == "__main__":
    start_game()
