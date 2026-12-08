# -*- coding: utf-8 -*-
"""Cars Freestyle packs (preview-page style)."""


def register(_p):
    _p(
        "Do you have a car?",
        "subway_bus_commute",
        logic="先答没有自己的车，说明日常地铁公交通勤，再对比以后想开车的想法。",
        kitHint="地铁通勤素材：诚实无车，出行靠轨交与公交，仍完整回答「有车吗」。",
        words={
            "正面回答": ["No, not my own", "I am a student", "Family has one"],
            "来源或举例": ["subway line", "bus from the station", "student ID discount"],
            "频次": ["twice a day on school days", "rush hour sometimes"],
            "感受": ["cheap and reliable", "hope to drive later"],
        },
        sample=(
            "No, I do not have my own car — I am still a student. "
            "I usually take the subway and then a short bus ride to campus. "
            "I do that twice a day on weekdays, even when rush hour is crowded. "
            "It is cheap and reliable, though I would like to learn to drive in a few years."
        ),
        sampleZh=(
            "没有，我还没自己的车，还是学生。"
            "平时先坐地铁，再换一小段公交到学校。"
            "工作日每天往返，高峰有时很挤。"
            "省钱也准时，不过几年后想学开车。"
        ),
    )
    _p(
        "Do you have a car?",
        "family_car_passenger",
        logic="先答家里有车但非自己的，再讲假期当乘客出行，顺带说暂无驾照。",
        kitHint="全家开车：父亲或家人有车，本人坐车多，区分「家里有」和「我有」。",
        words={
            "正面回答": ["Not mine", "My dad drives", "We share one family car"],
            "来源或举例": ["weekend trips", "supermarket runs", "holiday highways"],
            "频次": ["a few times a month", "longer drives in summer"],
            "感受": ["comfortable as passenger", "want my licence someday"],
        },
        sample=(
            "I do not have a car of my own, but my family has one and my dad usually drives. "
            "I often sit in the back on weekend trips to the supermarket or relatives' homes. "
            "In summer we might take longer highway drives a few times. "
            "I enjoy being a passenger for now, but I hope to get a licence later."
        ),
        sampleZh=(
            "我自己没车，但家里有一辆，大多是爸爸开。"
            "周末去超市或走亲戚我常坐后座。"
            "夏天偶尔会开更远的高速几次。"
            "当乘客挺舒服，以后也想考驾照。"
        ),
    )
    _p(
        "What do you remember about car journeys as a child?",
        "hometown_local_food",
        logic="先回忆坐车回乡，再写路上细节与到家吃小吃，频率与感受跟车程走。",
        kitHint="回乡小吃线：爸妈开车回老家、服务区零食、到家吃熟悉摊位——必须是 car，不能改答大巴。",
        words={
            "正面回答": ["Yes, holiday car trips", "Back to my hometown", "Snacks in the car"],
            "来源或举例": ["my dad driving", "rest-stop snacks", "breakfast stall near home"],
            "频次": ["every Spring Festival", "once or twice a year"],
            "感受": ["a bit long but happy", "the food made it worth it"],
        },
        sample=(
            "Yes — I remember car trips back to my hometown when I was a kid. "
            "My dad drove, and my mum packed snacks; we always stopped for a quick bite near our old neighbourhood. "
            "We did that every Spring Festival, and maybe once more in summer. "
            "The ride felt long, but I was happy because hometown food was waiting."
        ),
        sampleZh=(
            "记得小时候坐车回老家。"
            "爸爸开车，妈妈带零食，到老街口那家早餐摊总会停一下。"
            "每年春节一次，夏天偶尔再去。"
            "路有点长，但想到家乡小吃就开心。"
        ),
    )
    _p(
        "What do you remember about car journeys as a child?",
        "family_car_passenger",
        logic="聚焦家人开车出游的具体画面：谁开车、去哪、车上玩什么。",
        kitHint="假期乘客视角：后座看风景、父亲放歌，天然适合「童年车程」。",
        words={
            "正面回答": ["Back seat view", "Dad's driving", "Singing along"],
            "来源或举例": ["sea-side cities", "toll stations", "comic books in the car"],
            "频次": ["summer holidays", "once or twice a summer"],
            "感受": ["safe and happy", "miss those slow trips"],
        },
        sample=(
            "What sticks in my mind is sitting in the back while my dad drove us to nearby cities in summer. "
            "He played old songs on the radio, and I read comics or counted bridges out of the window. "
            "We might do one or two of those trips each holiday. "
            "I felt safe and happy, and I kind of miss how slow and relaxed those journeys were."
        ),
        sampleZh=(
            "印象最深是夏天爸爸开车带我们周边城市玩，我坐在后面。"
            "车里放着老歌，我看漫画或数桥。"
            "每个假期大概一两次。"
            "觉得很安心开心，也怀念那种慢悠悠的路途。"
        ),
    )
    _p(
        "What kind of car would you like to own?",
        "subway_bus_commute",
        logic="先描述理想车型，理由来自通勤痛点（挤、远），地铁经历作对比动机。",
        kitHint="地铁素材引出「以后想要小巧省油、好停车」的车，地铁仅作 contrast。",
        words={
            "正面回答": ["A small electric car", "Easy to park", "Not too expensive"],
            "原因或时间": ["after I graduate", "tired of rush-hour crowds", "short city trips"],
            "频次": ["would use daily for work", "weekend drives sometimes"],
            "感受": ["more freedom", "worth saving for"],
        },
        sample=(
            "I would like a small electric car that is easy to park in the city. "
            "After I graduate and start work, I am tired of squeezing onto the subway every rush hour. "
            "I would use it daily for commuting and maybe short weekend trips. "
            "It would give me more freedom, so I think it is worth saving up for."
        ),
        sampleZh=(
            "我想要一辆好停放的小纯电动车。"
            "毕业后上班不想天天高峰挤地铁。"
            "平时通勤，周末短途也能开。"
            "更自由，值得攒钱买。"
        ),
    )
    _p(
        "What kind of car would you like to own?",
        "family_car_passenger",
        logic="先答想要的家庭用车类型，联系假期全家出游经验说空间与舒适。",
        kitHint="全家出游经历支撑「大空间 SUV、能装行李」的喜好。",
        words={
            "正面回答": ["A comfy SUV", "Room for family", "Good boot space"],
            "原因或时间": ["learn to drive first", "copy what worked on trips", "within budget"],
            "频次": ["family outings monthly", "long drives on holidays"],
            "感受": ["practical dream", "excited to plan routes"],
        },
        sample=(
            "I would love a comfortable SUV with space for my parents and luggage. "
            "Our family trips taught me that a bigger boot makes holidays much easier. "
            "Once I pass my driving test, I would use it for monthly family outings and longer holiday drives. "
            "It is a practical dream, and I already enjoy planning routes on maps."
        ),
        sampleZh=(
            "我想要一辆舒服的 SUV，能坐下家人还能装行李。"
            "全家出游让我觉得大后备箱特别省事。"
            "考完驾照后想每月家庭出门、假期跑远点。"
            "务实一点的梦想，我已经爱在地图上排路线了。"
        ),
    )
    _p(
        "How do you usually get around your city?",
        "subway_bus_commute",
        logic="正面说主要交通方式，按时间线描述典型一天，再讲高峰影响。",
        kitHint="地铁公交是本题主轴；措辞直接用 PDF 里的 subway / bus / rush hour。",
        words={
            "正面回答": ["Subway first", "Then a bus", "Walking the last bit"],
            "原因": ["fast in traffic", "student discount", "station near home"],
            "时间线+行为描述": ["leave after breakfast", "transfer at one stop", "arrive before class"],
            "影响": ["usually on time", "crowded but cheap"],
        },
        sample=(
            "I usually use the subway and then take a bus for the last part. "
            "The station is about a ten-minute walk from home, and the student card saves money. "
            "On a normal school day I leave after breakfast, transfer once, and arrive before the first class. "
            "Rush hour is crowded, but it is still cheaper and more predictable than taxis."
        ),
        sampleZh=(
            "我主要坐地铁，最后再换一段公交。"
            "家到站点步行十来分钟，学生卡也省钱。"
            "平常吃完早饭出门，换乘一次，赶在第一节课前到。"
            "高峰很挤，但比打车便宜也更可控。"
        ),
    )
    _p(
        "How do you usually get around your city?",
        "family_car_passenger",
        logic="分场景：平日轨交，周末或采购时坐家里车，形成完整出行习惯。",
        kitHint="全家开车补「非日常」场景；平日仍可交代地铁，但车是补充细节。",
        words={
            "正面回答": ["Mix of modes", "Public transport weekdays", "Family car weekends"],
            "原因": ["dad needs the car for work", "subway faster alone", "shopping needs space"],
            "时间线+行为描述": ["bike to station weekdays", "car for big shops Saturday"],
            "影响": ["flexible routine", "less stress carrying bags"],
        },
        sample=(
            "On weekdays I still take the subway to school because it is faster when I am alone. "
            "On Saturdays my dad often drives if we buy heavy things or visit relatives across town. "
            "I walk or cycle to the station in the morning, and I sit in the passenger seat on family errands. "
            "That mix keeps my routine flexible and saves me from carrying huge bags on the train."
        ),
        sampleZh=(
            "工作日我一个人还是坐地铁上学，比较快。"
            "周六买东西多或跨城走亲戚时常常爸爸开车。"
            "早上步行或骑车去站点，家里办事我就坐副驾驶。"
            "这样安排灵活，也不用提着大包挤地铁。"
        ),
    )
    _p(
        "How do you think cars will change in the future?",
        "subway_bus_commute",
        logic="先总述电动化与共享化，用本市地铁扩建造对比，谈对出行格局的影响。",
        kitHint="地铁视角看未来：车更绿、更少私有，轨交与小车分工更清。",
        words={
            "正面回答": ["More electric", "Smarter systems", "Fewer private owners maybe"],
            "举例或原因": ["battery progress", "subway networks growing", "ride apps"],
            "作用或影响": ["cleaner air downtown", "less parking pressure"],
            "感受": ["hopeful", "still need good transit"],
        },
        sample=(
            "I think cars will become more electric and connected, with software handling a lot of driving tasks. "
            "At the same time, cities like mine keep extending subway lines, so some trips may shift to rail. "
            "That could mean cleaner air downtown and less pressure to find parking. "
            "I feel hopeful, but good public transport still needs to grow with those changes."
        ),
        sampleZh=(
            "我觉得车会更电动、更智能，很多驾驶任务交给软件。"
            "我们城市地铁也在延长，部分出行会转到轨交。"
            "市中心空气和停车压力可能都会好转。"
            "我挺乐观，但公交地铁也得同步跟上。"
        ),
    )
    _p(
        "How do you think cars will change in the future?",
        "family_car_passenger",
        logic="从家庭用车需求出发谈自动驾驶、安全与长途体验的变化。",
        kitHint="假期公路旅行经验用来举例未来车内娱乐与辅助驾驶。",
        words={
            "正面回答": ["Safer motorways", "More driver assistance", "Better in-car tech"],
            "举例或原因": ["family road trips", "tired drivers", "navigation updates"],
            "作用或影响": ["fewer accidents", "more relaxing holidays"],
            "感受": ["excited but cautious", "rules must keep up"],
        },
        sample=(
            "I imagine future family cars will be much safer on motorways, with sensors watching tired drivers. "
            "When we drive for holidays, maps and music already update live — that will only get smoother. "
            "Passengers might relax or chat more while the car handles boring highway stretches. "
            "I am excited about that, but laws and training need to keep up so people trust the technology."
        ),
        sampleZh=(
            "以后家用车上高速应该更安全，系统能发现司机疲劳。"
            "我们度假自驾时导航和音乐已实时更新，以后会更顺。"
            "枯燥高速段可能交给辅助驾驶，乘客更能休息聊天。"
            "我很期待，但法规培训也得跟上，大家才信得过。"
        ),
    )
    _p(
        "Do you prefer to be a driver or a passenger?",
        "family_car_passenger",
        logic="对比题：先亮明更爱当乘客，分别写开车与坐车特点，落在家庭出游感受。",
        kitHint="假期坐车舒服、不看路，是「乘客派」切口；开车留到选项对比。",
        words={
            "正面回答": ["Passenger for now", "Not ready to drive long trips"],
            "选项1的特点与作用": ["driver: control and timing", "needs focus and licence"],
            "选项2的特点与作用": ["passenger: rest and enjoy view", "chat with family"],
            "个人感受": ["less stress", "happy to help navigate"],
        },
        sample=(
            "For now I prefer being a passenger, especially on family holidays. "
            "As a driver you must watch every lane and stay calm in traffic, which takes a lot of focus. "
            "As a passenger I can nap, enjoy the scenery, or help with navigation and snacks. "
            "That feels less stressful, so I am happy in the back seat until I am a confident driver."
        ),
        sampleZh=(
            "眼下我更喜欢当乘客，尤其是全家出游。"
            "开车得一直盯路、堵车也不能慌，很费神。"
            "坐车可以打盹、看风景，或帮忙导航、分零食。"
            "压力小很多，驾照练熟前我都愿坐后排。"
        ),
    )
    _p(
        "Do you prefer to be a driver or a passenger?",
        "subway_bus_commute",
        logic="先表态短期偏好乘客/坐车，对比自己将来想开车的原因与地铁习惯。",
        kitHint="地铁通勤者：现阶段不爱开车堵路，但未来想自己握方向盘；选项对比要清晰。",
        words={
            "正面回答": ["Passenger today", "Driver maybe later"],
            "选项1的特点与作用": ["driver: freedom and direct routes", "parking headaches"],
            "选项2的特点与作用": ["passenger on transit: read or rest", "no fuel worries"],
            "个人感受": ["practical choice now", "curious to try driving"],
        },
        sample=(
            "Right now I prefer being a passenger, whether on the subway or in a friend's car. "
            "Driving looks free because you choose the route, but parking and fuel are headaches in a big city. "
            "On the train I can read or rest without watching the road. "
            "Later, when I have more experience, I would like to try driving myself for short trips."
        ),
        sampleZh=(
            "目前我更愿意当乘客，坐地铁或坐朋友车都一样。"
            "开车看似自由选路线，但在大城市停车加油都烦。"
            "坐地铁我能看书休息，不用看路。"
            "以后有经验了，短途也想自己试开一开。"
        ),
    )

    # --- Did you enjoy traveling by car when you were a kid? (xihao) ---
    _p(
        "Did you enjoy traveling by car when you were a kid?",
        "family_car_passenger",
        logic="先答喜欢童年坐家里车，再讲后座看风景，补假期次数和开心感受。",
        kitHint="全家开车是童年车程主线，不改成地铁或大巴。",
        words={
            "正面回答": ["Yes, I really did", "I enjoyed traveling by car", "Back seat was fun"],
            "原因或时间": ["my dad drove", "window seat", "nearby towns in summer"],
            "频次": ["once or twice every summer", "on holiday trips"],
            "感受": ["safe and happy", "the ride felt easy"],
        },
        sample=(
            "Yes, I really did. I enjoyed traveling by car as a kid, "
            "sitting in the back while my dad drove to nearby towns so I could look out of the window. "
            "We took those trips once or twice every summer holiday. "
            "I felt safe and happy, and the ride never felt too long."
        ),
        sampleZh=(
            "喜欢。小时候坐车出门我很开心，"
            "爸爸开车去附近小镇，我坐后面看窗外。"
            "每个暑假大概一两次。"
            "觉得安心又高兴，路也不觉得太长。"
        ),
    )
    _p(
        "Did you enjoy traveling by car when you were a kid?",
        "subway_bus_commute",
        logic="先答喜欢坐车回老家，细节是零食和后座，地铁只留在现在，不能变成童年主线。",
        kitHint="这套料若答成童年坐地铁就跑题；主线必须仍是 car trip。",
        words={
            "正面回答": ["Yes, the car trips", "Holiday rides home", "Not a city bus"],
            "原因或时间": ["parents drove to my grandparents", "snacks in the back", "when I was small"],
            "频次": ["every Spring Festival", "once a year at least"],
            "感受": ["excited", "a bit long but worth it"],
        },
        sample=(
            "Yes, those car trips were the part I enjoyed. "
            "My parents drove, and I ate snacks in the back seat on the way to my grandparents. "
            "We did that every Spring Festival when I was a kid. "
            "I felt excited the whole way, even when the ride was a bit long."
        ),
        sampleZh=(
            "喜欢，印象深的是那些坐车的路。"
            "爸妈开车，我在后座吃零食，去爷爷奶奶家。"
            "小时候每年春节都去。"
            "一路都挺兴奋，虽然有时有点久。"
        ),
    )

    # --- What types of cars do you like? (xihao) ---
    _p(
        "What types of cars do you like?",
        "family_car_passenger",
        logic="先说喜欢空间大的家用车，用全家出游说明原因，再讲以后频率和舒服感受。",
        kitHint="假期坐家里车，自然落到宽敞、能坐一家人的车型。",
        words={
            "正面回答": ["Comfortable family cars", "Room for people and bags", "Not tiny sports cars"],
            "原因或时间": ["holiday trips together", "we can sit and talk", "after I learn to drive"],
            "频次": ["a few times a month", "weekend family outings"],
            "感受": ["practical", "more relaxed"],
        },
        sample=(
            "I like comfortable family cars with space for people and bags. "
            "On holiday trips our car felt easy because we could all sit and talk. "
            "After I learn to drive, I would use a car like that a few times a month. "
            "It feels practical, and much more relaxed than a very small car."
        ),
        sampleZh=(
            "我喜欢能坐人、能装包的舒服家用车。"
            "假期出门时大家坐在一起聊天，就不觉得挤。"
            "学会开车后，想一个月用几次。"
            "很实用，也比很小的车放松。"
        ),
    )
    _p(
        "What types of cars do you like?",
        "subway_bus_commute",
        logic="先说喜欢好停的小车，原因是高峰地铁太挤，再讲通勤频率和更自由的感受。",
        kitHint="地铁通勤只解释为什么想要小型城市车，题干仍是车型。",
        words={
            "正面回答": ["Small city cars", "Easy to park", "Not a big SUV"],
            "原因或时间": ["rush hour on the subway is crowded", "short city trips", "after class or work"],
            "频次": ["a few weekdays", "keep the subway on the busiest mornings"],
            "感受": ["freer", "less tired of crowds"],
        },
        sample=(
            "I like small cars that are easy to park in the city. "
            "The subway is fine most days, but rush hour is crowded and I cannot choose the time. "
            "I would drive a small car on some weekdays and still take the subway on the busiest mornings. "
            "A car like that would feel freer for short trips."
        ),
        sampleZh=(
            "我喜欢在城里好停的小车。"
            "地铁平时还行，但高峰很挤，时间也不能自己选。"
            "有些工作日想开小车，最挤的早上仍坐地铁。"
            "短途会更自由一点。"
        ),
    )

    # --- What do you usually do when there is a traffic jam? (xingwei) ---
    _p(
        "What do you usually do when there is a traffic jam?",
        "subway_bus_commute",
        logic="先说堵车就改乘地铁，说明怕迟到，再按下车、走路、进站的顺序，最后说影响。",
        kitHint="堵车时的做法就是换乘地铁，直接扣 what do you do。",
        words={
            "正面回答": ["I leave the road and take the subway", "I switch if the jam is bad"],
            "原因": ["a bus just sits there", "I do not want to be late for class"],
            "时间线+行为描述": ["check the map", "walk to the station", "catch the next train"],
            "影响": ["a bit later but less stuck", "I feel calmer"],
        },
        sample=(
            "I usually leave the road and take the subway if the traffic jam is bad. "
            "A bus or taxi just sits there, and I do not want to be late for class. "
            "I check the map, walk to the nearest station, and catch the next train. "
            "I may arrive a bit later, but I feel less stuck."
        ),
        sampleZh=(
            "堵得厉害时，我一般离开路面改坐地铁。"
            "公交或出租车只能干等，我不想上课迟到。"
            "先看地图，走到最近的站，坐下一班车。"
            "可能晚一点到，但没那么被困住。"
        ),
    )
    _p(
        "What do you usually do when there is a traffic jam?",
        "family_car_passenger",
        logic="先说待在家里车里等，说明下高速不安全，再讲车上聊天听歌，最后说等待没那么难受。",
        kitHint="乘客视角：堵车时不能下车，只能在车里等。",
        words={
            "正面回答": ["I stay in the car and wait", "I do not get out"],
            "原因": ["my dad is driving", "it is not safe to get out on a fast road"],
            "时间线+行为描述": ["look out of the window", "chat with my family", "play quiet music until the cars move"],
            "影响": ["the wait feels shorter", "we still arrive without extra stress"],
        },
        sample=(
            "I usually stay in the car and wait. "
            "My dad is already driving, and getting out on a fast road is not safe. "
            "I look out of the window, chat, or play quiet music until the traffic moves. "
            "The wait feels shorter, and we still get there without extra stress."
        ),
        sampleZh=(
            "我一般就待在车里等。"
            "爸爸已经在开，在快车道下车也不安全。"
            "我就看窗外、聊天，或放点轻音乐，直到车能动。"
            "等待没那么长，也不会更着急。"
        ),
    )

    # --- Do you think car colours are important? (guandian) ---
    _p(
        "Do you think car colours are important?",
        "family_car_passenger",
        logic="先说不太重要，用家里那辆普通银色车举例，再讲颜色最多帮认车，最后说更在意舒服。",
        kitHint="全家那辆车颜色很普通，用来说明颜色不是出行理由。",
        words={
            "正面回答": ["Not really", "Colour is not a big deal", "Our car is plain silver"],
            "举例或原因": ["I never chose a trip because of the colour", "any family car was fine"],
            "作用或影响": ["a light colour is easier to find in a car park", "that is the only use"],
            "感受": ["I care more about a comfortable seat", "colour can wait"],
        },
        sample=(
            "Not really. Our family car is a plain silver one, and I never chose a trip because of the colour. "
            "A light colour is a bit easier to find in a big car park, but that is all. "
            "It does not change how the ride feels. "
            "I care more about a comfortable seat than a bright colour."
        ),
        sampleZh=(
            "不太重要。家里那辆就是普通银色，我从不会因为颜色决定出不出门。"
            "浅色在大停车场好找一点，也就这点用处。"
            "坐起来舒不舒服，颜色改变不了。"
            "我更在意座位舒服，而不是颜色亮不亮。"
        ),
    )
    _p(
        "Do you think car colours are important?",
        "subway_bus_commute",
        logic="先说有一点重要，用夜里路上看车的经历说明，再讲浅色更显眼，最后说自己仍多坐地铁但觉得亮色更安全。",
        kitHint="地铁公交只是观察车流的场景，观点仍落在车身颜色。",
        words={
            "正面回答": ["A little, yes", "Colour matters for safety", "Not for fashion"],
            "举例或原因": ["dark cars are harder to see at night", "I notice this near the station"],
            "作用或影响": ["a light colour helps other drivers see you", "safer in traffic"],
            "感受": ["I would feel safer in a bright car", "I still take the subway most days"],
        },
        sample=(
            "I think car colours matter a little. "
            "Near the station I notice dark cars are harder to see at night. "
            "A light colour helps other drivers notice you in traffic, so it is safer. "
            "I would feel better in a bright car, even though I still take the subway most days."
        ),
        sampleZh=(
            "我觉得车的颜色有一点重要。"
            "在地铁站附近，我注意到夜里深色车不太好认。"
            "浅色让别的司机更容易看见，路上更安全。"
            "我更放心亮色的车，虽然平时还是多坐地铁。"
        ),
    )