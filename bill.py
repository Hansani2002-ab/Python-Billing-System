from tkinter import *
import math,random,os
from tkinter import messagebox

class Bill_App:
    def __init__(self, root):
        self.root = root
        self.root.title("Billing System")
        self.root.geometry("1350x700+0+0")
        bg_color = "#074463"

        title = Label(self.root, text="Billing System", bd=12, relief=GROOVE,bg=bg_color, fg="white", font=("times new roman", 30, "bold"), pady=2)
        title.pack(fill=X)

        #========variables===========
        #=========Cosmetics==========
        self.soap=IntVar()
        self.facecream=IntVar()
        self.facewash=IntVar()
        self.spray=IntVar()
        self.gell=IntVar()
        self.lotion=IntVar()
        #=========Grocery===========
        self.rice=IntVar()
        self.food_oil=IntVar()
        self.sugar=IntVar()
        self.wheat=IntVar()
        self.daal=IntVar()
        self.tea=IntVar()
        #=========Cool drink========
        self.cocacola=IntVar()
        self.fanta=IntVar()
        self.creamsoda=IntVar()
        self.necto=IntVar()
        self.sprite=IntVar()
        self.orangecrush=IntVar()

        #========Total product price and Tax variables=======
        self.cosmetics_price=StringVar()
        self.grocery_price=StringVar()
        self.cold_drink_price=StringVar()

        self.cosmetics_tax=StringVar()
        self.grocery_tax=StringVar()
        self.cold_drink_tax=StringVar()

        #========Customer=========
        self.c_name=StringVar()
        self.c_phon=StringVar()
        self.bill_no=StringVar()
        x=random.randint(1000,9999)
        self.bill_no.set(str(x))
        self.search_bill=StringVar()

        # ========= Customer Details Frame =========
        F1 = LabelFrame(self.root,bd=10,relief=GROOVE, text="Customer Details", font=("times new roman", 15, "bold"), fg="gold", bg=bg_color)
        F1.place(x=0, y=80, relwidth=1)

        # Customer Name
        cname_lbl = Label(F1, text="Customer Name", bg=bg_color, fg="white", font=("times new roman", 18, "bold"))
        cname_lbl.grid(row=0, column=0, padx=20, pady=5)

        cname_txt = Entry(F1, width=15,textvariable=self.c_name, font="arial 15", bd=7, relief=SUNKEN)
        cname_txt.grid(row=0, column=1, padx=10, pady=5)

        # Phone Number
        cphn_lbl = Label(F1, text="Phone Number", bg=bg_color, fg="white",font=("times new roman", 18, "bold"))
        cphn_lbl.grid(row=0, column=2, padx=20, pady=5)

        cphn_txt = Entry(F1, width=15,textvariable=self.c_phon, font="arial 15", bd=7, relief=SUNKEN)
        cphn_txt.grid(row=0, column=3, padx=10, pady=5)

        # Bill Number
        c_bill_lbl = Label(F1, text="Bill Number", bg=bg_color, fg="white", font=("times new roman", 18, "bold"))
        c_bill_lbl.grid(row=0, column=4, padx=20, pady=5)

        c_bill_txt = Entry(F1, width=15,textvariable=self.search_bill, font="arial 15", bd=7, relief=SUNKEN)
        c_bill_txt.grid(row=0, column=5, padx=10, pady=5)

        # ✅ Search Button
        bill_btn = Button(F1, text="Search",command=self.find_bill, width=10, bd=7, font="arial 12 bold")
        bill_btn.grid(row=0, column=6, padx=10, pady=10)

        #==========Cosmetics Frame=====
        
        F2=LabelFrame(self.root,bd=10,relief=GROOVE, text="Cosmetics", font=("times new roman", 15, "bold"), fg="gold", bg=bg_color)
        F2.place(x=5, y=180, width=325,height=380)

        bath_lbl=Label(F2,text="Bath Soap",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=0,column=0,padx=10,pady=10,sticky="w")
        bath_txt=Entry(F2,width=10,textvariable=self.soap,font=("times new roman",16,"bold"),bd=5,relief=SUNKEN).grid(row=0,column=1,padx=10,pady=10)

        Face_cream_lbl=Label(F2,text="Face cream",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=1,column=0,padx=10,pady=10,sticky="w")
        Face_cream_txt=Entry(F2,width=10,textvariable=self.facecream,font=("times new roman",16,"bold"),bd=5,relief=SUNKEN).grid(row=1,column=1,padx=10,pady=10)

        Face_w_lbl=Label(F2,text="Face Wash",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=2,column=0,padx=10,pady=10,sticky="w")
        Face_w_txt=Entry(F2,width=10,textvariable=self.facewash,font=("times new roman",16,"bold"),bd=5,relief=SUNKEN).grid(row=2,column=1,padx=10,pady=10)

        hair_s_lbl=Label(F2,text="Hair Spray",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=3,column=0,padx=10,pady=10,sticky="w")
        hair_s_txt=Entry(F2,width=10,textvariable=self.spray,font=("times new roman",16,"bold"),bd=5,relief=SUNKEN).grid(row=3,column=1,padx=10,pady=10)

        hair_g_lbl=Label(F2,text="Hair Gell",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=4,column=0,padx=10,pady=10,sticky="w")
        hair_g_txt=Entry(F2,width=10,textvariable=self.gell,font=("times new roman",16,"bold"),bd=5,relief=SUNKEN).grid(row=4,column=1,padx=10,pady=10)

        body_lbl=Label(F2,text="Body Lotion",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=5,column=0,padx=10,pady=10,sticky="w")
        body_txt=Entry(F2,width=10,textvariable=self.lotion,font=("times new roman",16,"bold"),bd=5,relief=SUNKEN).grid(row=5,column=1,padx=10,pady=10)

        #==========Grocery  Frame=========

        F3=LabelFrame(self.root,bd=10,relief=GROOVE, text="Grocery Items", font=("times new roman", 15, "bold"), fg="gold", bg=bg_color)
        F3.place(x=340, y=180, width=325,height=380)

        g1_lbl=Label(F3,text="Rice",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=0,column=0,padx=10,pady=10,sticky="w")
        g1_txt=Entry(F3,width=10,textvariable=self.rice,font=("times new roman",16,"bold"),bd=5,relief=SUNKEN).grid(row=0,column=1,padx=10,pady=10)

        g2_lbl=Label(F3,text="Food Oil",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=1,column=0,padx=10,pady=10,sticky="w")
        g2_txt=Entry(F3,width=10,textvariable=self.food_oil,font=("times new roman",16,"bold"),bd=5,relief=SUNKEN).grid(row=1,column=1,padx=10,pady=10)

        g3_lbl=Label(F3,text="Sugar",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=2,column=0,padx=10,pady=10,sticky="w")
        g3_txt=Entry(F3,width=10,textvariable=self.sugar,font=("times new roman",16,"bold"),bd=5,relief=SUNKEN).grid(row=2,column=1,padx=10,pady=10)

        g4_lbl=Label(F3,text="Wheat",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=3,column=0,padx=10,pady=10,sticky="w")
        g4_txt=Entry(F3,width=10,textvariable=self.wheat,font=("times new roman",16,"bold"),bd=5,relief=SUNKEN).grid(row=3,column=1,padx=10,pady=10)

        g5_lbl=Label(F3,text="Daal",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=4,column=0,padx=10,pady=10,sticky="w")
        g5_txt=Entry(F3,width=10,textvariable=self.daal,font=("times new roman",16,"bold"),bd=5,relief=SUNKEN).grid(row=4,column=1,padx=10,pady=10)

        g6_lbl=Label(F3,text="Tea",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=5,column=0,padx=10,pady=10,sticky="w")
        g6_txt=Entry(F3,width=10,textvariable=self.tea,font=("times new roman",16,"bold"),bd=5,relief=SUNKEN).grid(row=5,column=1,padx=10,pady=10)

        #=========Cool Drink Frame======

        F4=LabelFrame(self.root,bd=10,relief=GROOVE, text="Cool Drinks", font=("times new roman", 15, "bold"), fg="gold", bg=bg_color)
        F4.place(x=670, y=180, width=325,height=380)

        c1_lbl=Label(F4,text="Coca-cola",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=0,column=0,padx=10,pady=10,sticky="w")
        c1_txt=Entry(F4,width=10,textvariable=self.cocacola,font=("times new roman",16,"bold"),bd=5,relief=SUNKEN).grid(row=0,column=1,padx=10,pady=10)

        c2_lbl=Label(F4,text="Fanta",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=1,column=0,padx=10,pady=10,sticky="w")
        c2_txt=Entry(F4,width=10,textvariable=self.fanta,font=("times new roman",16,"bold"),bd=5,relief=SUNKEN).grid(row=1,column=1,padx=10,pady=10)

        c3_lbl=Label(F4,text="CreamSoda",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=2,column=0,padx=10,pady=10,sticky="w")
        c3_txt=Entry(F4,width=10,textvariable=self.creamsoda,font=("times new roman",16,"bold"),bd=5,relief=SUNKEN).grid(row=2,column=1,padx=10,pady=10)

        c2_lbl4_lbl=Label(F4,text="Necto",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=3,column=0,padx=10,pady=10,sticky="w")
        c4_txt=Entry(F4,width=10,textvariable=self.necto,font=("times new roman",16,"bold"),bd=5,relief=SUNKEN).grid(row=3,column=1,padx=10,pady=10)

        c5_lbl=Label(F4,text="Sprite",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=4,column=0,padx=10,pady=10,sticky="w")
        c5_txt=Entry(F4,width=10,textvariable=self.sprite,font=("times new roman",16,"bold"),bd=5,relief=SUNKEN).grid(row=4,column=1,padx=10,pady=10)

        c6_lbl=Label(F4,text="Orangecrush",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=5,column=0,padx=10,pady=10,sticky="w")
        c6_txt=Entry(F4,width=10,textvariable=self.orangecrush,font=("times new roman",16,"bold"),bd=5,relief=SUNKEN).grid(row=5,column=1,padx=10,pady=10)

        #=====Bill Area======

        F5=Frame(self.root,bd=10,relief=GROOVE)
        F5.place(x=1010, y=180, width=500,height=380)
        bill_title=Label(F5,text="Bill Area",font="arial 15 bold",bd=7,relief=GROOVE).pack(fill=X)
        scrol_y=Scrollbar(F5,orient=VERTICAL)
        self.txtarea=Text(F5,yscrollcommand=scrol_y.set)
        scrol_y.pack(side=RIGHT,fill=Y)
        scrol_y.config(command=self.txtarea.yview)
        self.txtarea.pack(fill=BOTH,expand=1)

      #======ButtonFrame=====

        F6=LabelFrame(self.root,bd=10,relief=GROOVE, text="Bill Menu", font=("times new roman", 15, "bold"), fg="gold", bg=bg_color)
        F6.place(x=0,y=560,relwidth=1,height=200)
        m1=Label(F6,text="Total cosmetics price",bg=bg_color,fg="white",font=("times new roman",14,"bold")).grid(row=0,column=0,padx=20,pady=1,sticky="w")
        m1_txt=Entry(F6,width=18,textvariable=self.cosmetics_price,font="arial 10 bold",bd=7,relief=SUNKEN).grid(row=0,column=1,padx=10,pady=1)
     
        m2=Label(F6,text="Total Grocery price",bg=bg_color,fg="white",font=("times new roman",14,"bold")).grid(row=1,column=0,padx=20,pady=1,sticky="w")
        m2_txt=Entry(F6,width=18,textvariable=self.grocery_price,font="arial 10 bold",bd=7,relief=SUNKEN).grid(row=1,column=1,padx=10,pady=1)

        m3=Label(F6,text="Total Cooldrink price",bg=bg_color,fg="white",font=("times new roman",14,"bold")).grid(row=2,column=0,padx=20,pady=1,sticky="w")
        m3_txt=Entry(F6,width=18,textvariable=self.cold_drink_price,font="arial 10 bold",bd=7,relief=SUNKEN).grid(row=2,column=1,padx=10,pady=1)
     
        c1=Label(F6,text="Cosmetics Tax",bg=bg_color,fg="white",font=("times new roman",14,"bold")).grid(row=0,column=2,padx=20,pady=1,sticky="w")
        c1_txt=Entry(F6,width=18,textvariable=self.cosmetics_tax,font="arial 10 bold",bd=7,relief=SUNKEN).grid(row=0,column=3,padx=10,pady=1)
     
        c2=Label(F6,text="Grocery Tax",bg=bg_color,fg="white",font=("times new roman",14,"bold")).grid(row=1,column=2,padx=20,pady=1,sticky="w")
        c2_txt=Entry(F6,width=18,textvariable=self.grocery_tax,font="arial 10 bold",bd=7,relief=SUNKEN).grid(row=1,column=3,padx=10,pady=1)

        c3=Label(F6,text="Cooldrink Tax",bg=bg_color,fg="white",font=("times new roman",14,"bold")).grid(row=2,column=2,padx=20,pady=1,sticky="w")
        c3_txt=Entry(F6,width=18,textvariable=self.cold_drink_tax,font="arial 10 bold",bd=7,relief=SUNKEN).grid(row=2,column=3,padx=10,pady=1)
     
        btn_F=Frame(F6,bd=7,relief=GROOVE)
        btn_F.place(x=740,width=680,height=105)

        total_btn=Button(btn_F,command=self.total,text="Total",bg="cadetblue",fg="white",bd=5,pady=15,width=11,font="arial 12 bold").grid(row=0,column=0,padx=5,pady=5)
        GBill_btn=Button(btn_F,text="Generate Bill",command=self.bill_area,bg="cadetblue",fg="white",bd=5,pady=15,width=11,font="arial 12 bold").grid(row=0,column=1,padx=5,pady=5)
        Clear_btn=Button(btn_F,text="Clear",command=self.clear_data,bg="cadetblue",fg="white",bd=5,pady=15,width=11,font="arial 12 bold").grid(row=0,column=2,padx=5,pady=5)
        Exit_btn=Button(btn_F,text="Exit",command=self.Exit_app,bg="cadetblue",fg="white",bd=5,pady=15,width=11,font="arial 12 bold").grid(row=0,column=3,padx=5,pady=5)
        self.welcome_bill()


    def total(self):
            self.c_s_p=(self.soap.get()*40)
            self.c_fc_p=(self.facecream.get()*120)
            self.c_fw_p=(self.facewash.get()*60)
            self.c_hs_p=(self.spray.get()*180)
            self.c_hg_p=(self.gell.get()*140)
            self.c_bl_p=(self.lotion.get()*180)

            self.total_cosmetics_price=float(
                                        self.c_s_p+
                                        self.c_fc_p+ 
                                        self.c_fw_p+
                                        self.c_hs_p+
                                        self.c_hg_p+
                                        self.c_bl_p
                        )
            self.cosmetics_price.set("Rs. "+str(self.total_cosmetics_price))
            self.c_tax=round(self.total_cosmetics_price * 0.05, 2)
            self.cosmetics_tax.set("Rs. " + str(self.c_tax))

            
       
            self.g_r_p=(self.rice.get()*80)
            self.g_f_p=(self.food_oil.get()*180)
            self.g_s_p=(self.sugar.get()*60)
            self.g_w_p=(self.wheat.get()*240)
            self.g_d_p=(self.daal.get()*45)
            self.g_t_p=(self.tea.get()*150)
            self.total_grocery_price=float(
                                        self.g_r_p+
                                        self.g_f_p+
                                        self.g_s_p+
                                        self.g_w_p+
                                        self.g_d_p+
                                        self.g_t_p

        )
            self.grocery_price.set("Rs. "+str(self.total_grocery_price))
            self.g_tax=round(self.total_grocery_price*0.1,2)
            self.grocery_tax.set("Rs. "+str(self.g_tax))



            self.d_c_p=(self.cocacola.get()*60)
            self.d_f_p=(self.fanta.get()*60)
            self.d_s_p=(self.creamsoda.get()*50)
            self.d_n_p=(self.necto.get()*45)
            self.d_p_p=(self.sprite.get()*40)
            self.d_o_p=(self.orangecrush.get()*60)
    
            self.total_cooldrinks_price=float(
                                        self.d_c_p+
                                        self.d_f_p+
                                        self.d_s_p+
                                        self.d_n_p+
                                        self.d_p_p+
                                        self.d_o_p
        )
            self.cold_drink_price.set("Rs. "+str(self.total_cooldrinks_price))
            self.d_tax=round(self.total_cooldrinks_price*0.05,2)
            self.cold_drink_tax.set("Rs. "+str(self.d_tax))
        
            self.Total_bill=float(self.total_cosmetics_price+self.total_grocery_price+self.total_cooldrinks_price
                                  +self.c_tax+self.g_tax+self.d_tax)

    def welcome_bill(self):
        self.txtarea.delete('1.0',END)
        self.txtarea.insert(END,"\tWelcome Webcode Reatil")
        self.txtarea.insert(END,f"\n Bill Number: {self.bill_no.get()}")
        self.txtarea.insert(END,f"\n Customer Name: {self.c_name.get()}")
        self.txtarea.insert(END,f"\n Phone Number: {self.c_phon.get()}")
        self.txtarea.insert(END,f"\n===================================================")
        self.txtarea.insert(END,f"\n Products\t\tQTY\t\tPrice")
        self.txtarea.insert(END,f"\n===================================================")

    def bill_area(self):
        if self.c_name.get()=="" or self.c_phon.get()=="":
            messagebox.showerror("Error","Customer details are must")
        elif self.cosmetics_price.get() == "Rs. 0.0" and self.grocery_price.get() == "Rs. 0.0" and self.cold_drink_price.get() == "Rs. 0.0":
            messagebox.showerror("Error", "No Product purchased")

        else:
          self.welcome_bill()

        #==========Cosmetics=============
        if self.soap.get()!=0:
            self.txtarea.insert(END,f"\n Bath Soap\t\t{self.soap.get()}\t\t{self.c_s_p}")
        if self.facecream.get()!=0:
            self.txtarea.insert(END,f"\n face cream\t\t{self.facecream.get()}\t\t{self.c_fc_p}")
        if self.facewash.get()!=0:
            self.txtarea.insert(END,f"\n face wash\t\t{self.facewash.get()}\t\t{self.c_fw_p}")
        if self.spray.get()!=0:
            self.txtarea.insert(END,f"\n hair spray\t\t{self.spray.get()}\t\t{self.c_hs_p}")
        if self.gell.get()!=0:
            self.txtarea.insert(END,f"\n hair gell\t\t{self.gell.get()}\t\t{self.c_hg_p}")
        if self.lotion.get()!=0:
            self.txtarea.insert(END,f"\n body lotion\t\t{self.lotion.get()}\t\t{self.c_bl_p}")

       #===========Grocery=============
        if self.rice.get()!=0:
            self.txtarea.insert(END,f"\n Rice\t\t{self.rice.get()}\t\t{self.g_r_p}")
        if self.food_oil.get()!=0:
            self.txtarea.insert(END,f"\n Food oil\t\t{self.food_oil.get()}\t\t{self.g_f_p}")
        if self.sugar.get()!=0:
            self.txtarea.insert(END,f"\n Sugar\t\t{self.sugar.get()}\t\t{self.g_s_p}")
        if self.wheat.get()!=0:
            self.txtarea.insert(END,f"\n Wheat\t\t{self.wheat.get()}\t\t{self.g_w_p}")
        if self.daal.get()!=0:
            self.txtarea.insert(END,f"\n Daal\t\t{self.daal.get()}\t\t{self.g_d_p}")
        if self.tea.get()!=0:
            self.txtarea.insert(END,f"\n Tea\t\t{self.tea.get()}\t\t{self.g_t_p}")

        #========Cooldrink==============
        if self.cocacola.get()!=0:
            self.txtarea.insert(END,f"\n Coca cola\t\t{self.cocacola.get()}\t\t{self.d_c_p}")
        if self.fanta.get()!=0:
            self.txtarea.insert(END,f"\n Fanta\t\t{self.fanta.get()}\t\t{self.d_f_p}")
        if self.creamsoda.get()!=0:
            self.txtarea.insert(END,f"\n Cream soda\t\t{self.creamsoda.get()}\t\t{self.d_s_p}")
        if self.necto.get()!=0:
            self.txtarea.insert(END,f"\n Necto\t\t{self.necto.get()}\t\t{self.d_n_p}")
        if self.sprite.get()!=0:
            self.txtarea.insert(END,f"\n Sprite\t\t{self.sprite.get()}\t\t{self.d_p_p}")
        if self.orangecrush.get()!=0:
            self.txtarea.insert(END,f"\n Orangecrush\t\t{self.orangecrush.get()}\t\t{self.d_o_p}")


        self.txtarea.insert(END,f"\n---------------------------------------------------")
        if self.cosmetics_tax.get()!="Rs. 0.0":
            self.txtarea.insert(END,f"\n Cosmetics Tax\t\t\t\t\t{self.cosmetics_tax.get()}")
        if self.grocery_tax.get()!="Rs. 0.0":
            self.txtarea.insert(END,f"\n Grocery Tax\t\t\t\t\t{self.grocery_tax.get()}")
        if self.cold_drink_tax.get()!="Rs. 0.0":
            self.txtarea.insert(END,f"\n Cold Drink Tax\t\t\t\t\t{self.cold_drink_tax.get()}")
        
        self.txtarea.insert(END,f"\n Total Bill: \t\t\t Rs. {self.Total_bill}")
        self.txtarea.insert(END,f"\n---------------------------------------------------")
        self.save_bill()

    def save_bill(self):
        op=messagebox.askyesno("Save Bill","Do you want to save the bill?")
        if op>0:
            self.bill_data=self.txtarea.get('1.0',END)
            f1=open("bills/"+str(self.bill_no.get())+".txt","w")
            f1.write(self.bill_data)
            f1.close()
            messagebox.showinfo("Saved",f"Bill no, : {self.bill_no.get()} saved successfully")
        else:
            return
        
    def find_bill(self):
        present="no"
        for i in os.listdir("bills/"):
           if i.split('.')[0]==self.search_bill.get():
               f1=open(f"bills/{i}","r")
               self.txtarea.delete('1.0',END)
               for d in f1:
                   self.txtarea.insert(END,d)
               self.txtarea.insert(END,f1)
               f1.close()
               present="yes"
           if present=="no":
               messagebox.showerror("Error","Invalid Bill No.")

    def clear_data(self):
     op=messagebox.askyesno("Exit","Do you really want to clear data?")
     if op>0:
        #=========Cosmetics==========
        self.soap.set(0)
        self.facecream.set(0)
        self.facewash.set(0)
        self.spray.set(0)
        self.gell.set(0)
        self.lotion.set(0)
        #=========Grocery===========
        self.rice.set(0)
        self.food_oil.set(0)
        self.sugar.set(0)
        self.wheat.set(0)
        self.daal.set(0)
        self.tea.set(0)
        #=========Cool drink========
        self.cocacola.set(0)
        self.fanta.set(0)
        self.creamsoda.set(0)
        self.necto.set(0)
        self.sprite.set(0)
        self.orangecrush.set(0)

        #========Total product price and Tax variables=======
        self.cosmetics_price.set("")
        self.grocery_price.set("")
        self.cold_drink_price.set("")

        self.cosmetics_tax.set("")
        self.grocery_tax.set("")
        self.cold_drink_tax.set("")

        #========Customer=========
        self.c_name.set("")
        self.c_phon.set("")
        self.bill_no.set("")
        x=random.randint(1000,9999)
        self.bill_no.set(str(x))
        self.search_bill.set("")
        self.welcome_bill()

    def Exit_app(self):
        op=messagebox.askyesno("Exit","Do you really want to exit?")
        if op>0:
            self.root.destroy()
        


if __name__ == "__main__":
    root = Tk()
    obj = Bill_App(root)
    root.mainloop()
