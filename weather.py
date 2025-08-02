# # before using it install request-html and lxml both
# # My user-Agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36

# #  span id=wob_tm
# from requests_html import HTMLSession
# import speech_to_text

# S= HTMLSession()
# query="bengaluru"
# url=f"https://www.google.com/search?q=weather+{query}"

# r= S.get(url,headers={'User-Agent':"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"})
# r.html.render()
# temp=r.html.find('span#wob_tm',first=True)
# temp.text
# print(temp)
# # unit=r.html.find('div.vk_bk.wob-unit span#wob_t',first=True)
# # print(unit)
# # desc=r.html.find('span#wob_dc',first=True)
# # print(desc)

