import streamlit as st
import sqlite3

def up ():
    s,y,m,d,t=st.columns(5)
    with s:
     c=st.selectbox("событие",[" ",'жип','лж','п2в','бд','обучение','концерты','тусы',"экзамены"])
    with y:
     go=st.selectbox("год",[" ","2022","2023","2024","2025","2026"])
    with m:
     me=st.selectbox("месяц",[" ","январь","февраль","март","апрель","май","июнь","июль","август","сентябрь","октябрь","ноябрь","декабрь"])
    with d:
     g=[' ']+[str(i)for i in range(1,32)]
     da=st.selectbox("день",g)
    with t:
     ty=st.selectbox("тип контента",["видео","фото","аудио","документ"])
    f=[c,go,me,da,ty]
    uploaded_file = st.file_uploader("выберите файл", max_upload_size=3072)
    if uploaded_file is not None and st.button("внести"):
      file_bytes = uploaded_file.getvalue()
      conn = sqlite3.connect('mydatabase.db')
      cursor = conn.cursor()
      cursor.execute('''
        INSERT INTO media_files (sob,god,mes,day,tag, file_d)
        VALUES (?, ?,?,?,?,?)
        ''', (f[0],f[1],f[2],f[3],f[4],file_bytes))

      conn.commit()
      conn.close()

      st.success("Файл успешно сохранён в базу данных!")
      
def ser ():
    s,y,m,d,t=st.columns(5)
    with s:
     c=st.selectbox("событие",[" ",'жип','лж','п2в','бд','обучение','концерты','тусы',"экзамены","всё"])
    with y:
     go=st.selectbox("год",[" ","2022","2023","2024","2025","2026","всё"])
    with m:
     me=st.selectbox("месяц",[" ","январь","февраль","март","апрель","май","июнь","июль","август","сентябрь","октябрь","ноябрь","декабрь","всё"])
    with d:
     g=[' ']+[str(i)for i in range(1,32)]+["всё"]
     da=st.selectbox("день",g)
    with t:
     ty=st.selectbox("тип контента",["видео","фото","аудио","документ","всё"])
    f=[c,go,me,da,ty]
   
    if  st.button("поиск"):
     if "всё"not in f:
       conn = sqlite3.connect('mydatabase.db')
       cursor = conn.cursor()
       cursor.execute('''
                    SELECT * FROM media_files 
                    WHERE sob = ? AND god = ? AND mes = ? AND day = ? AND tag = ?     
        ''',(c,go,me,da,ty))
       r=cursor.fetchall()

       conn.commit()
       conn.close()
       for row in r:
         if row[5]=="видео":
          v=row[6]
          st.video(v) 
         elif row[5]=="фото":
           i=row[6]
           st.image(i)
         elif row[5]=="аудио":
           a=row[6]
           st.audio(a)
         elif row[5]=="документ":
           d=row[6]
           st.pdf(d)
     else:
        l=[]
        for i in range(5):
         p=f[i]
         if p=="всё":
          l.append('%')
         else:
          l.append(p)
        conn = sqlite3.connect('mydatabase.db')
        cursor = conn.cursor()
        cursor.execute('''
                    SELECT * FROM media_files 
                    WHERE sob LIKE ? AND god LIKE ? AND mes LIKE ? AND day LIKE ? AND tag LIKE ?     
        ''',(l[0],l[1],l[2],l[3],l[4]))
        r=cursor.fetchall()

 
        conn.commit()
        conn.close()
        for row in r:
         if row[5]=="видео":
          v=row[6]
          st.video(v) 
         elif row[5]=="фото":
           i=row[6]
           st.image(i)
         elif row[5]=="аудио":
           a=row[6]
           st.audio(a)
         elif row[5]=="документ":
           d=row[6]
           st.pdf(d)
upl=st.Page(up,title="загрузить в базу")
s=st.Page(ser,title="поиск ")
pg = st.navigation([upl, s])
st.set_page_config(page_title="Data manager")
pg.run()
