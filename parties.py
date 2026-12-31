import json
K='https://www.kidsempire.com/store-locator/kids-empire-%s/birthday-party';o={}
def add(i,cost,what,link,own=True): o[f'lb-{i:03}']=dict(cost=cost,what=what,link=link,own=own,checked='2026-12-31')
ke='A party host, a table for 2.5 hours, drinks and all-day play. $150 deposit.'
for i,s,c in((18,'north-riverside','$56.90 per child'),(19,'algonquin','$51.90 per child'),(20,'bolingbrook',None),(21,'deerfield','$54.90 per child'),(22,'evanston',None),(23,'palatine-deer-grove','From $32.90 per child'),(24,'villa-park','$50.90 per child'),(25,'west-chicago','$52.90 per child')): add(i,c,ke,K%s)
hk='Private party room, a host and drinks. Up to 10 children in the smallest package.'
add(10,None,'All-inclusive packages with a host, a private room, admission and drinks.','https://bolingbrook.hyperkidzplay.com/party-packs')
add(11,'From $349 for 10 children',hk,'https://niles.hyperkidzplay.com/kids-birthday-party.php');add(12,'From $349 for 10 children, Monday to Thursday',hk,'https://wheaton.hyperkidzplay.com/party-packs')
for i in range(60,68): add(i,'Packages from $249','Pizza, games and a party host.','https://www.chuckecheese.com/austin/birthday-party-venues-chicago/')
add(49,None,'Three party packages with a private room and museum admission. The basic party includes 30 guests.','https://www.kohlchildrensmuseum.org/celebrations/birthdays/')
add(46,None,'Unlimited museum time and 90 minutes in a private party room.','https://dupagechildrens.org/visit/parties/')
add(7,None,'Two hours with playtime, a private room and a party attendant. They suggest asking 12 weeks ahead.','https://www.skokieparks.org/exploritorium-birthdays/')
add(44,None,'Birthday and private event rentals.','https://www.cmoaklawn.org/parties-and-rental')
add(52,None,'Several party options, with or without their party team.','https://southloop.playstreetmuseum.com/birthday-parties')
add(73,None,'For ages 3 to 11, with zoo admission. 15 to 40 guests for a private area.','https://www.brookfieldzoo.org/birthdayparties')
add(74,None,'Indoor and outdoor party spaces at the zoo.','https://cosleyzoo.org/birthday-parties/')
add(13,None,'Party packages with snack packs and a small gift for each child.','https://app.getoccasion.com/p/n/Xz78L4lP/v5')
G='https://mykidlist.com/?p=42277';N='https://naperville.macaronikid.com/directory/category/6455640668c398085cfa0dc9/party-venues'
for i in(2,3): add(i,None,'Private party room, a host, food and all-day play.',G,False)
for i in(35,36): add(i,None,'Party rentals with food and decorations. You bring the cake.',G,False)
add(1,None,'Private party rooms and 10 attractions.',N,False);add(37,None,'Birthday parties for ages 7 and under.',N,False)
add(39,None,'Party rooms, including an art and play party.','https://birthday-party-venues.pages.dev/indoor-playground/chicago/wonderplay-and-coffee-chicago',False)
add(96,None,'Birthday and group packages.','https://www.enjoyillinois.com/explore/listing/haunted-trails-family-entertainment-centers',False)
add(92,None,'Birthday and group packages.','https://local.aarp.org/place/enchanted-castle-of-lombard-lombard-il.html',False)
add(99,None,'14 private party rooms and several packages.','https://birthday-party-venues.pages.dev/amusement-center/villa-park/safari-land-villa-park',False)
add(34,None,'Peppa Pig themed birthday parties.','https://www.chicagokids.com/resources/detail/23928/peppa-pig-world-of-play',False)
add(32,None,'Birthday packages with themed decorations, for ages 6 and under.','https://www.familyaction.com/activity/marshmallow-play-chicago',False)
add(42,None,'Several party packages with games and activities.','https://mommypoppins.com/chicago-kids/toddler-birthday-party-places-in-chicago',False)
json.dump(o,open('parties.json','w'),ensure_ascii=False,indent=1);print(len(o),sum(x['own'] for x in o.values()),'own site')
