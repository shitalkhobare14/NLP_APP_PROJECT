from tkinter import *
from mydb import Database
from tkinter import messagebox
from myapi import *
class NLPApp:
    def __init__(self):
        # create a db object
        self.dbo = Database()
        self.apio = API()
        # load login gui
        self.root = Tk()
        self.root.title('NLPApp')

        self.root.geometry('600x650')
        self.root.configure(bg ='#34495E')

        self.login_gui()
        self.root.mainloop()

    def login_gui(self):
        self.clear()
        heading = Label(self.root,text='NLPApp',bg ='#34495E',fg='white')
        heading.pack(pady=(30,30))
        heading.configure(font=('verdana',24,'bold'))

        label1 = Label(self.root,text = 'Enter Email')
        label1.pack(pady=(10,10))
        self.email_input = Entry(self.root,width=30)
        self.email_input.pack(pady=(5,10))

        label2 = Label(self.root, text='Enter Password')
        label2.pack(pady=(10, 10))
        self.password_input = Entry(self.root, width=30,show='.')
        self.password_input.pack(pady=(5, 10))

        login_button = Button( self.root,text='Login',width=10,command=self.perform_login)
        login_button.pack(pady = (10,10))

        label3 = Label(self.root, text='Not a member?')
        label3.pack(pady=(10, 10))

        redairect_button = Button(self.root, text='Register Now',command=self.register_gui)
        redairect_button.pack(pady=(10, 10))

    def register_gui(self):
        self.clear()

        heading = Label(self.root, text='NLPApp', bg='#34495E', fg='white')
        heading.pack(pady=(30, 30))
        heading.configure(font=('verdana', 24, 'bold'))

        label0 = Label(self.root, text='Enter Name')
        label0.pack(pady=(10, 10))
        self.name_input = Entry(self.root, width=30)
        self.name_input.pack(pady=(5, 10))

        label1 = Label(self.root, text='Enter Email')
        label1.pack(pady=(10, 10))
        self.email_input = Entry(self.root, width=30)
        self.email_input.pack(pady=(5, 10))

        label2 = Label(self.root, text='Enter Password')
        label2.pack(pady=(10, 10))
        self.password_input = Entry(self.root, width=30, show='.')
        self.password_input.pack(pady=(5, 10))

        register_button = Button(self.root, text='Register', width=10,command=self.perform_register)
        register_button.pack(pady=(10, 10))

        label3 = Label(self.root, text='Alreday  a member?')
        label3.pack(pady=(10, 10))

        redairect_button = Button(self.root, text='Login Now',command=self.login_gui)
        redairect_button.pack(pady=(10, 10))

    def clear(self):
        # clear the existing gui
        for i in self.root.pack_slaves():
            # print(i)
            i.destroy()

    def perform_register(self):
        # fetch data from gui
        name = self.name_input.get()
        email = self.email_input.get()
        password = self.password_input.get()
        # print(name,email,password)
        response = self.dbo.add_data(name,email,password)

        if response:
            print('Registration sucessful')
            messagebox.showinfo('Sucess','Registration Sucessfully! You can login now')
        else:
            print('email exist')
            messagebox.showerror('Error','Email already exists')

    def perform_login(self):
        email = self.email_input.get()
        password = self.password_input.get()
        response = self.dbo.search(email,password)

        if response:
            messagebox.showinfo('sucess','Login Sucessfully')
            self.houme_gui()
        else:
            messagebox.showerror('error','Incorrect email/password')

    def houme_gui(self):
        self.clear()
        heading = Label(self.root, text='NLPApp', bg='#34495E', fg='white')
        heading.pack(pady=(30, 30))
        heading.configure(font=('verdana', 24, 'bold'))

        sentiment_button = Button(self.root, text='Sentiment Analysis', width=20, command=self.sentiment_gui)
        sentiment_button.pack(pady=(10, 10))

        ner_button = Button(self.root, text='Name Entity Eecognation', width=20, command=self.ner)
        ner_button.pack(pady=(10, 10))

        emotion_button = Button(self.root, text='Emotion Prediction', width=20, command=self.perform_register)
        emotion_button.pack(pady=(10, 10))

        logout_button = Button(self.root, text='Loginout', command=self.login_gui)
        logout_button.pack(pady=(10, 10))

    def sentiment_gui(self):
        self.clear()
        heading = Label(self.root, text='NLPApp', bg='#34495E', fg='white')
        heading.pack(pady=(30, 30))
        heading.configure(font=('verdana', 24, 'bold'))

        heading2 = Label(self.root, text='Sentiment Analysis', bg='#34495E', fg='white')
        heading2.pack(pady=(30, 30))
        heading2.configure(font=('verdana', 24))

        label3 = Label(self.root, text='Enter the text')
        label3.pack(pady=(10, 10))

        self.sentiment_input = Entry(self.root, width=50)
        self.sentiment_input.pack(pady=(5, 10))

        sentiment_button = Button(self.root, text='Analyze Sentiment', command=self.do_sentiment_analysis)
        sentiment_button.pack(pady=(10, 10))

        self.sentiment_result = Label(self.root, text='',bg='#34495E',fg='white')
        self.sentiment_result.pack(pady=(10, 10))
        self.sentiment_result.configure(font=('verdana'))

        gooback_butten = Button(self.root, text='Go Back', command=self.houme_gui)
        gooback_butten.pack(pady=(10, 10))
    def do_sentiment_analysis(self):
        text = self.sentiment_input.get()
        result = self.apio.sentiment_analysis(text)
        print(result)
        #for i in result['sentiment']:
           # print(i,result['sentiment'][i])
        self.sentiment_result['text'] = result



nlp = NLPApp()
