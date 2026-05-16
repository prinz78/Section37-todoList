import tkinter as tkt
import psycopg2 as ps



# TODO : 1- cree l'interface grahique

class GetGraphicInformations():
    def __init__(self):
        self.task = " "
        self.ent = " "
        self.frm = tkt
        self.lbl = tkt
        self.val_lbl = tkt
        self.general_window = tkt

    def labl_display(self):
# TODO : 3- afficher les taches

        lbl_get = self.ent.get()
        print(lbl_get)
        count = len(self.general_window.winfo_children())
        self.val_lbl = tkt.StringVar(value=" ")
        self.val_lbl.set(lbl_get)
        self.lbl = tkt.Label(self.frm,
                             bg="Black",
                             textvariable=self.val_lbl,
                             padx=50,
                             pady=10,
                             fg='white'
                              )
        self.lbl.grid(row=1,column=0)


    def graph_interface(self,task_num):
        self.task = task_num
        general_window = tkt.Tk()

        self.frm = tkt.Frame(padx=80,pady=200, bg='violet')
        self.ent = tkt.Entry(self.frm, fg = 'white', bg='blue')
        self.ent.insert(0,self.task)

        btn_1 = tkt.Button(self.frm,
                         fg='red',
                         padx=5,
                         pady=5,
                         text='+',
                         command=self.labl_display)
        btn_2 = tkt.Button(self.frm,
                         fg='red',
                         padx=5,
                         pady=5,
                         text='/')
        btn_3 = tkt.Button(self.frm,
                         fg='red',
                         padx=5,
                         pady=5,
                         text='-')


        btn_1.grid(row=0,column=1)
        btn_2.grid(row=0,column=2)
        btn_3.grid(row=0,column=3)
        self.ent.grid(row=0,column=0)

        self.frm.pack()
        general_window.geometry("+650+200")
        general_window.mainloop()

# TODO : 2- integration de la classe des taches

#fermeture de la fenetre apres apyue sur le bouton X : general_window.protocol("WM_DELETE_WINDOW", fermer)



# TODO : 4- ajouter la liste des taches

# TODO : 5- mise a jour de la valeur des taches

# TODO : 6- terminer et supriner une tache


dispplay_screen = GetGraphicInformations()

dispplay_screen.graph_interface("say")

