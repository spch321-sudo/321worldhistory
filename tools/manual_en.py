# English user guide: python3 tools/manual_en.py -> en/manual.html
# Screenshots come from tools/manshots.py (en/img/man)
import os, re, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = re.search(r'CSS = """(.*?)"""', open(ROOT + '/tools/manual.py', encoding='utf-8').read(), re.S).group(1)
CSS = CSS.replace('font:22px/1.9 -apple-system,"PingFang TC","Noto Sans TC","Microsoft JhengHei",sans-serif', 'font:21px/1.7 -apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif')
S = []
def sec(i, t, *items): S.append((i, t, items))

sec('a', 'Getting to know the app',
 ('p', '321 World History puts the Bible, church history and world history on one timeline, so that we can see it: history is not a pile of dates. It is His story.'),
 ('i', 'splash', 'When you open the app you see this screen first. Tap “Enter.”'),
 ('p', 'The app has five lines, each with its own color:'),
 ('s', ['Gold: Salvation. The Bible and church history.', 'Purple: Israel. The history of this people.', 'Wine red: Prophecy. What God said beforehand, and how it came true.', 'Blue: World. Major events among the nations.', 'Green: East. China and Asia.']),
 ('p', 'At the bottom of the screen are five buttons: River, Eras, That Year, Prophecy and Me. Tap one to go there.'))

sec('b', 'Putting the app on your home screen',
 ('p', 'Once it is on your home screen it works like any other app. One tap opens it, and you can read what you have already opened even without the internet.'),
 ('p', 'iPhone and iPad:'),
 ('s', ['Open the app’s address in Safari.', 'Tap the Share button at the bottom of the screen (a square with an arrow pointing up).', 'Scroll down and tap “Add to Home Screen.”', 'Tap “Add” at the top right. The 321 World History icon appears on your home screen.']),
 ('p', 'Android phones:'),
 ('s', ['Open the app’s address in Chrome.', 'Tap the three dots at the top right.', 'Tap “Add to Home screen” or “Install app.”', 'Tap “Install” or “Add.”']),
 ('t', 'If you opened the link inside a chat app such as WhatsApp, LINE or WeChat, first tap the menu at the top right and choose “Open in browser,” then follow the steps above.'))

sec('c', 'The River: five lines side by side',
 ('i', 'river', 'Tap “River” at the bottom to see the whole timeline.'),
 ('s', ['The row of colored buttons at the top is the five lines. Tap one to hide that line, and tap again to show it.', 'The second row, “Major, Key, All,” decides how much you see. Start with “Major,” and move to “Key” or “All” when you know your way around.', 'Tap “✝ To the center” and the screen jumps to the time of Jesus’ birth.', 'Scrolling up and down moves you backward and forward in time.']),
 ('i', 'event', 'Tap any event and a panel opens with an explanation and Scripture.'),
 ('s', ['When you have read it, tap “✕” at the top right to close.', 'The button under the explanation takes you straight to the story for that era.']))

sec('d', 'Twelve eras, 121 stories',
 ('i', 'eras', 'Tap “Eras” at the bottom.'),
 ('p', 'From top to bottom this page shows: On this day, People, Empires, Maps and the five themes, and below them the twelve eras.'),
 ('i', 'era', 'Open an era and you first see “At the same time”: what was happening in the Bible, in the world and in the East. Below are the stories of that era.'),
 ('i', 'unit', 'Tap a story to begin reading.'),
 ('p', 'Each story has these parts, from top to bottom:'),
 ('s', ['At the same time: what else was happening in the world when this story took place.', 'The story itself, told as a story.', 'What God was doing: God’s hand in these events.', '321 Light: what this history says to our lives.', 'Reflect, Group discussion, and Prayer.', 'Scripture: tap a reference to read the passage (World English Bible).']))

sec('e', 'Listening: read-aloud and background music',
 ('p', 'When your eyes are tired, or you are walking or doing housework, you can listen.'),
 ('s', ['Open a story and tap “▶ Listen to this story” under the title.', 'The app reads sentence by sentence, and the sentence being read lights up.', 'Soft background music plays along automatically.', 'Tap “🎵 Background music” to change the music, adjust the volume or turn it off. (The music panel and track names are still in Chinese.)', 'To stop, use pause or stop on the bar at the bottom of the screen.']),
 ('p', 'To change the voice or speed: tap “Me” at the bottom, and under “Settings” choose a Voice (Andrew, Ava or Ryan) and a Speed (Slow, Medium or Fast).'),
 ('t', 'Listening needs the internet. If there is no sound the first time, check whether your phone is on silent, then tap again.'))

sec('f', 'Highlighting and writing notes',
 ('p', 'When a sentence speaks to you, you can highlight it and write down what you received.'),
 ('i', 'hl', 'Tap the sentence in the story and this panel opens.'),
 ('s', ['Choose a color and the sentence is highlighted.', 'To write a few words, type in the “My notes” box and tap “Save.”', 'Tap “Listen from here” and the app starts reading from that sentence.', 'To remove a highlight, tap the sentence again and tap “Remove highlight.”']),
 ('p', 'All your highlights are kept on the “Me” page, where you can go back to them at any time.'))

sec('g', 'Quizzes and medals',
 ('i', 'unitbtn', 'At the end of every story are “Finished: tick it off” and “✎ Quiz (5 questions).”'),
 ('i', 'quiz', 'Tap “Quiz.” One question appears at a time, with three answers to choose from.'),
 ('i', 'quiz2', 'You see at once whether you were right, and the correct answer turns green. Tap “Next question” to go on.'),
 ('s', ['Four or more right out of five is a pass, and the story is ticked off automatically.', 'If you do not pass, never mind. Read the story again and tap “Try again.”', 'Pass every story in an era and you earn that era’s medal.']),
 ('i', 'me', 'Tap “Me” at the bottom to see how many stories you have read and passed, and the medals for the twelve eras.'))

sec('h', 'People',
 ('i', 'people', 'On the “Eras” page, tap “👤 People.”'),
 ('s', ['Type a name in the box, such as “Paul” or “Confucius,” to find that person.', 'Tap the colored buttons to see only the people of one line.']),
 ('i', 'person', 'Tap a person to see who they were and when they lived.'),
 ('s', ['Tap the story button to read the story they appear in.', 'Tap “See the world in their time” to see who else was alive and what was happening while they lived.']))

sec('i', 'On this day',
 ('p', 'At the top of the “Eras” page is a card that tells you what happened in history on today’s date.'),
 ('i', 'today', 'Tap it for the details.'),
 ('s', ['Tap the story button to read the related story.', 'Tap “See the world that year” to see what was happening elsewhere in the same year.', 'Tap the two dates at the bottom to go to the previous or next day that has an entry.', 'Tap “Back to today” to return to today’s date.']),
 ('t', 'Not every day has an entry. On a day with none, the card points you to the nearest one.'))

sec('i2', 'Empires',
 ('p', 'On the “Eras” page, tap “🏛 Empires.” This page sets the great empires of the Bible and of history side by side, and shows one thing: not one of them has lasted to this day.'),
 ('i', 'emp2', 'At the top is Daniel chapter 2, the great statue the king of Babylon saw in his dream: head of gold, chest of silver, belly of bronze, legs of iron, feet part iron and part clay, and a stone.'),
 ('i', 'emp3', 'Tap any part to see which kingdom it stands for, with the words of Scripture.'),
 ('s', ['Scroll down for the six empires of the Bible: Egypt, Assyria, Babylon, Persia, Greece and Rome.', 'Each card has a bar. The blue section is the time that empire existed, and the gold line marks the birth of the Lord Jesus.', 'Tap a card to see what it said of itself, how it met the people of God, and how it ended.', 'Farther down are the later empires, and last of all the kingdom that stands forever.']))

sec('i3', 'Maps',
 ('p', 'These stories happened in real places. On the “Eras” page, tap “🗺 Maps.”'),
 ('i', 'maps', 'There are ten maps in all: Abraham’s journey, the Exodus, exile and return, Paul’s four journeys, the gospel going east, and to the ends of the earth.'),
 ('i', 'map', 'Tap a map to open it. The numbers on the map are the stops along the way, in order.'),
 ('s', ['Tap “Next stop ›” to move forward one stop at a time. At each stop the text below tells what happened there, with Scripture.', 'You can also tap a number on the map, or a name under “Every stop.”', 'If the lettering is too small, tap “🔍 Enlarge map” and then slide the map with your finger.', 'Tap “See the world at that time” to see what was happening elsewhere.', 'At the bottom are “Related stories” to read next.']),
 ('i', 'map2', 'The stop you have reached turns gold.'),
 ('t', 'The routes are sketches joining the places named in the Bible and the histories. They are not exact roads. Distances are given in kilometers.'))

sec('j', 'That Year: what was happening in the world',
 ('i', 'year', 'Tap “That Year” at the bottom.'),
 ('s', ['Choose “BC” or “AD,” type a year, and tap “Go.”', 'If you do not know a year, use the ready-made buttons below, such as the reign of David, Confucius, the birth of Jesus or Martin Luther.', 'Use the ± buttons (10, 25, 50 or 100 years) to decide how wide a span to see.', '“📖 Start from Scripture” at the top: choose a book and a chapter to see where that passage sits in history.']))

sec('k', 'Prophecy and fulfillment',
 ('i', 'proph', 'Tap “Prophecy” at the bottom.'),
 ('s', ['Three numbers at the top show how many entries are fulfilled, being fulfilled and still to come.', 'The row of buttons below chooses a theme: Israel’s path, nations and empires, the birth, ministry and passion of Christ, resurrection and ascension, the Spirit, the church and the gospel, present, and future.', 'Tap any entry to open the comparison: “What was said beforehand” (the prophecy, with its verse and date) above, and “What came to pass” (the fulfillment, with its verse, date and a short note) below.', 'Tap “See that year” to see what was happening in the world in the year of fulfillment; “Previous” and “Next” let you read one entry after another.', '“See the prophecy line on the timeline” at the bottom shows the prophecies in order of date.']),
 ('t', 'The “Future” section lists only what the Bible plainly says and sets out no timetable. “But no one knows of that day and hour, not even the angels of heaven, but my Father only.” (Matthew 24:36)'))

sec('l', 'Searching, text size and language',
 ('p', 'At the top right of the screen are three buttons:'),
 ('s', ['🔍 Search: type a name, an event or a Scripture reference, for example “David.” Stories, people and timeline events are all found.', 'Aa: text size. Each tap goes up one step: Standard, Large, Extra large.', '🌐: language. Choose from Traditional Chinese, Simplified Chinese, English, Japanese, Korean, Indonesian and Cebuano.']),
 ('p', 'Under “Settings” on the “Me” page you can also choose a Light or Dark display.'))

sec('l2', 'Turning “At the same time” into an image',
 ('p', 'Every story and every era has an “At the same time” box, and so does “On this day.” Any of them can be made into an image to send to a group.'),
 ('i', 'card', 'Tap “🖼 Make an image to share” and the image is ready.'),
 ('s', ['Tap “Share” and choose the app you want to send it with.', 'Tap “Save to phone” to keep the image on your phone.', 'If nothing happens, press and hold the image and choose “Save Image” or “Share.”']))

sec('m', 'Reading together as a small group',
 ('s', ['Every story ends with group discussion questions.', 'Tap “Share the questions” to send the story’s title and its questions to your group chat.', 'When you meet, you might listen to part of the story together, share around the questions, and close by praying the prayer for that story together.']))

sec('n', 'Common questions',
 ('p', 'The screen is not showing the latest content?'),
 ('s', ['Tap “Me” at the bottom, scroll to the end, and tap “Check for updates.”', 'Or close the app completely and open it again.']),
 ('p', 'Can I use it without the internet?'),
 ('s', ['Stories and timelines you have already opened can be read offline.', 'Listening and background music need the internet.']),
 ('p', 'If I change phones, will my progress and highlights still be there?'),
 ('s', ['Progress, medals and highlights are stored on this phone. They are lost if you change phones or clear your browser data. Copy anything important into a notebook as well.']),
 ('p', 'Found a typo or a doubtful date?'),
 ('s', ['Please tell the coworkers who lead your group, and we will correct it as soon as we can.']))

def build(out):
    e = html.escape
    h = ['<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>321 World History User Guide</title><link rel="icon" href="../favicon.ico"><style>%s</style></head><body id="top">' % CSS]
    h.append('<header><h1>321 World History<br>User Guide</h1><p>Step by step through the app</p></header><main><div class="toc">')
    for n, (i, t, items) in enumerate(S): h.append('<a href="#%s">%d&nbsp;&nbsp;%s</a>' % (i, n + 1, e(t)))
    h.append('</div>')
    for n, (i, t, items) in enumerate(S):
        h.append('<section id="%s"><h2><b>%d</b>%s</h2>' % (i, n + 1, e(t)))
        for it in items:
            if it[0] == 'p': h.append('<p>%s</p>' % e(it[1]))
            elif it[0] == 's': h.append('<ol>' + ''.join('<li>%s</li>' % e(x) for x in it[1]) + '</ol>')
            elif it[0] == 'i': h.append('<figure><img loading="lazy" src="img/man/%s.jpg" width="390" height="720" alt="%s"><figcaption>%s</figcaption></figure>' % (it[1], e(it[2]), e(it[2])))
            elif it[0] == 't': h.append('<div class="tip">💡 %s</div>' % e(it[1]))
        h.append('<p class="top"><a href="#top">↑ Back to contents</a></p></section>')
    h.append('<footer>Xinpu Friend Church · Kingdom 321 Air Fellowship</footer></main><div class="back"><a href="index.html">‹ Back to the app</a></div></body></html>')
    os.makedirs(os.path.join(ROOT, 'en'), exist_ok=True)
    open(os.path.join(ROOT, out), 'w', encoding='utf-8').write('\n'.join(h))
build('en/manual.html')
print('manual_en ok', len(S), 'sections')
