"""Episode: GSTR-9 and 9C (25 Dec 2026). Example of the house style. Dark scenes: 0, 4, 7."""
from reelkit import *
D=[4,7,6,6,9,7,5,6]
DARKS={0,4,7}
def S1(c,t,d):
    kicker(c,"6 DAYS LEFT",t,RED)
    words(c,["Do you have","to file","GSTR-9?"],90,690,112,t,0.2)
    p=eb(seg(t,1.7,0.5)); cx,cy=300,1180
    c.save(); c.translate(cx,cy); c.scale(p,p); rr(c,-160,-170,320,340,30,BLUE); txt(c,0,-20,"31",150,ONACC,True,1,"c"); txt(c,0,80,"DEC",44,ONACC,True,0.8,"c"); c.restore()
    txt(c,520,1130,"GSTR-9 and 9C",44,INK,True,eo(seg(t,2.3,0.5)))
    txt(c,520,1190,"FY 2025-26",34,SOFT,False,eo(seg(t,2.6,0.5)))
    txt(c,520,1250,"Due date for both",30,SOFT,False,eo(seg(t,2.9,0.5)))
def S2(c,t,d):
    kicker(c,"WHO FILES",t)
    words(c,["Your turnover","decides it."],90,640,84,t,0.2)
    bx,by,bh=90,820,70; segs=[(0,252,BLUE,0.5),(252,252,GOLD,1.2),(504,336,RED,1.9)]
    rr(c,bx,by,840,bh,14,TINT)
    for off,w,col,a0 in segs:
        p=eo(seg(t,a0,0.6)); c.save(); rr(c,bx,by,840,bh,14,path_only=True); c.clip(); c.set_source_rgb(*col); c.rectangle(bx+off,by,w*p,bh); c.fill(); c.restore()
    txt(c,bx+252,by+bh+42,"\u20b92 cr",28,INK,True,eo(seg(t,1.2,0.4)),"c"); txt(c,bx+504,by+bh+42,"\u20b95 cr",28,INK,True,eo(seg(t,1.9,0.4)),"c")
    txt(c,bx,by-14,"Turnover, not to scale",22,MUTED,False,eo(seg(t,0.5,0.4)))
    row(c,1010,150,t,1.0,"TO \u20b92 CR",BLUE,"GSTR-9 is optional",["Exempt under Notification 15/2025-CT"])
    row(c,1180,150,t,2.0,"\u20b92 TO 5 CR",RED,"GSTR-9 is required",["GSTR-9C is not required"])
    row(c,1350,170,t,3.0,"ABOVE \u20b95 CR",RED,"GSTR-9 and GSTR-9C",["9C is self-certified, filed after 9"])
    foot(c,"Limits apply when turnover is more than the figure. Verify.",t,4.5)
def S3(c,t,d):
    kicker(c,"EXAMPLE",t)
    words(c,["Turnover is","counted per PAN."],90,640,84,t,0.2)
    def box(y,lab,val,a0):
        p=eo(seg(t,a0,0.5)); x=90-(1-p)*400; rr(c,x,y,840,130,22,CARD,BORDER,clamp(p*2)); txt(c,x+40,y+54,lab,30,SOFT,True,clamp(p*2)); txt(c,x+40,y+100,"registered under the same PAN",26,MUTED,False,clamp(p*2)); txt(c,x+800,y+82,val,50,INK,True,clamp(p*2),"r")
    box(900,"GSTIN 1","\u20b91.2 crore",0.8); box(1050,"GSTIN 2","\u20b91.5 crore",1.5)
    p=eo(seg(t,2.2,0.5)); txt(c,510,1250,"+",64,BLUE,True,p,"c")
    p=eb(seg(t,2.6,0.5)); c.save(); c.translate(510,1355); c.scale(p,p); rr(c,-420,-80,840,170,26,BLUE); txt(c,-380,-15,"PAN TOTAL",24,ONACC,True,0.8); v=1.2+1.5; n=eo(seg(t,2.7,1.0))*v; txt(c,380,60,f"\u20b9{n:.1f} crore",60,ONACC,True,1,"r"); c.restore()
    tag(c,90,1480,"GSTR-9 required",RED,t,3.9)
    txt(c,90,1590,"Each GSTIN still files its own return.",28,SOFT,False,eo(seg(t,4.5,0.5)))
def S4(c,t,d):
    kicker(c,"THE CALENDAR",t)
    words(c,["Three dates,","one deadline."],90,640,84,t,0.2)
    y0,y1=900,1500; x=130
    p=seg(t,0.6,3.8); c.set_source_rgb(*BORDER); c.set_line_width(8); c.move_to(x,y0); c.line_to(x,y1); c.stroke()
    c.set_source_rgb(*BLUE); c.move_to(x,y0); c.line_to(x,y0+(y1-y0)*eo(p)); c.stroke()
    items=[(900,"30 NOV","ITC cut-off has passed",["FY 2025-26 credit: claim by then, or when","GSTR-9 is filed if earlier."],BLUE,1.0),
           (1130,"31 DEC","GSTR-9 and 9C due",["Also the last day for the FY 2022-23","return (Section 44(2))."],BLUE,2.4),
           (1400,"1 JAN","Late fee starts",["Runs every day until both are filed."],RED,3.8)]
    for y,dt,ti,sub,col,a0 in items:
        p=eb(seg(t,a0,0.5)); c.set_source_rgba(*col,clamp(p*2)); c.arc(x,y,20*p,0,2*math.pi); c.fill()
        a=clamp(eo(seg(t,a0,0.5))*1.3); txt(c,190,y-8,dt,36,col,True,a); txt(c,190,y+36,ti,34,INK,True,a)
        for i,s in enumerate(sub): txt(c,190,y+78+i*34,s,27,SOFT,False,a)
    foot(c,"No extension had been notified in sources checked. Verify.",t,5.0)
def S5(c,t,d):
    kicker(c,"IF YOU ARE LATE",t,RED)
    words(c,["What a delay","costs."],90,640,84,t,0.2)
    sl=[("TO \u20b95 CR",50,"0.04%",BLUE,0.8),("\u20b95\u201320 CR",100,"0.04%",RED,1.4),("ABOVE \u20b920 CR",200,"0.5%",RED,2.0)]
    for i,(lab,v,cap,col,a0) in enumerate(sl):
        y=830+i*130; p=eo(seg(t,a0,0.5)); x=90-(1-p)*400
        rr(c,x,y,840,112,20,CARD,BORDER,clamp(p*2)); txt(c,x+30,y+48,lab,26,col,True,clamp(p*2)); txt(c,x+30,y+90,f"cap {cap} of State turnover",24,SOFT,False,clamp(p*2))
        n=int(v*eo(seg(t,a0+0.1,0.8))); txt(c,x+810,y+72,f"\u20b9{n} a day",46,INK,True,clamp(p*2),"r")
    p=eo(seg(t,3.4,0.5)); rr(c,90,1240,840,330,26,PANEL,None,p)
    txt(c,130,1300,"EXAMPLE",22,(0.85,0.75,0.45),True,p)
    txt(c,130,1356,"\u20b93 crore turnover, 20 days late",32,WHITE,True,eo(seg(t,3.8,0.4)))
    txt(c,130,1414,"\u20b950 \u00d7 20 days = \u20b91,000",36,WHITE,True,eo(seg(t,4.8,0.4)))
    txt(c,130,1466,"Cap: 0.04% of \u20b93 crore = \u20b912,000",28,(0.80,0.90,0.85),False,eo(seg(t,5.8,0.4)))
    txt(c,130,1526,"You pay \u20b91,000",40,(0.98,0.8,0.5),True,eb(seg(t,6.8,0.4)))
    txt(c,90,1620,"Per day, CGST and SGST combined. Verify.",24,MUTED,False,eo(seg(t,7.2,0.5)))
def check(c,x,y,p,col):
    c.set_source_rgba(*col,1); c.set_line_width(7); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    pts=[(x-14,y+2),(x-4,y+13),(x+16,y-12)]
    L1=math.dist(pts[0],pts[1]);L2=math.dist(pts[1],pts[2]);tot=L1+L2;d=p*tot
    c.move_to(*pts[0])
    if d<=L1:
        f=d/L1; c.line_to(pts[0][0]+(pts[1][0]-pts[0][0])*f,pts[0][1]+(pts[1][1]-pts[0][1])*f)
    else:
        c.line_to(*pts[1]); f=(d-L1)/L2; c.line_to(pts[1][0]+(pts[2][0]-pts[1][0])*f,pts[1][1]+(pts[2][1]-pts[1][1])*f)
    c.stroke()
def S6(c,t,d):
    kicker(c,"BEFORE YOU FILE",t)
    words(c,["Check these","three first."],90,640,84,t,0.2)
    its=[("Sales","GSTR-1 and 3B match your books",["File every pending monthly return first."],0.9),
         ("Credit","ITC ties to GSTR-2B and books",["Explain every difference before filing."],2.4),
         ("HSN","Table 17 follows GSTR-1 Table 12",["Rates changed on 22 Sep 2025:","split old and new rate rows."],3.9)]
    for i,(tg,ti,sub,a0) in enumerate(its):
        y=880+i*215; p=eo(seg(t,a0,0.5)); x=90-(1-p)*400
        rr(c,x,y,840,185,22,CARD,BORDER,clamp(p*2))
        c.set_source_rgba(*BORDER,1); c.set_line_width(5); c.arc(x+80,y+92,36,0,2*math.pi); c.stroke()
        cp=seg(t,a0+0.5,0.5)
        if cp>0:
            c.set_source_rgba(*BLUE,eo(cp)); c.arc(x+80,y+92,36,0,2*math.pi); c.fill(); check(c,x+80,y+92,cp,ONACC)
        txt(c,x+150,y+66,ti,32,INK,True,clamp(p*2))
        for k,s in enumerate(sub): txt(c,x+150,y+108+k*32,s,27,SOFT,False,clamp(p*2))
    foot(c,"Reconcile GSTR-1, 3B, 2B and books before filing.",t,5.5)
def S7(c,t,d):
    kicker(c,"TWO TRAPS",t,RED)
    words(c,["Filed is","final."],90,640,96,t,0.2)
    p=eb(seg(t,0.8,0.6)); cx,cy=210,1040
    c.save(); c.translate(cx,cy)
    c.set_source_rgb(*INK); c.set_line_width(16); c.set_line_cap(C.LINE_CAP_ROUND)
    lift=(1-eo(seg(t,1.4,0.5)))*36
    c.new_path(); c.move_to(-52,-20); c.line_to(-52,-40-lift); c.arc(0,-40-lift,52,math.pi,2*math.pi); c.line_to(52,-20); c.stroke()
    c.scale(p,p); rr(c,-90,-20,180,140,24,INK); c.set_source_rgb(*BG); c.arc(0,45,16,0,2*math.pi); c.fill(); c.restore()
    txt(c,380,1000,"GSTR-9 cannot be",40,INK,True,eo(seg(t,1.0,0.5))); txt(c,380,1050,"revised once filed.",40,INK,True,eo(seg(t,1.2,0.5)))
    txt(c,380,1100,"Reconcile first.",30,SOFT,False,eo(seg(t,1.6,0.5)))
    p2=eo(seg(t,2.4,0.5)); rr(c,90-(1-p2)*400,1250,840,230,24,CARD,BORDER,clamp(p2*2)); x=90-(1-p2)*400
    txt(c,x+40,1318,"FY 2022-23 return?",34,RED,True,clamp(p2*2)); txt(c,x+40,1374,"31 Dec 2026 is the last day.",32,INK,True,clamp(p2*2))
    txt(c,x+40,1424,"Section 44(2): three years from the due date.",24,SOFT,False,clamp(p2*2))
    foot(c,"Verify before filing.",t,3.2)
def S8(c,t,d):
    kicker(c,"NEED A CHECK?",t)
    words(c,["Comment","\u201cGSTR9\u201d"],90,690,120,t,0.2)
    p=eb(seg(t,1.4,0.5)); c.save(); c.translate(510,1070); c.scale(p,p); rr(c,-420,-65,840,130,65,BLUE); txt(c,0,16,"Free GST annual return check",36,ONACC,True,1,"c"); c.restore()
    txt(c,90,1290,"Consultancy Before Compliance",40,INK,True,eo(seg(t,2.2,0.5)))
    txt(c,90,1346,"CA Jaideep \u00b7 Varanasi \u00b7 @jaideep.ca",28,SOFT,False,eo(seg(t,2.6,0.5)))
    txt(c,90,1396,"Save this and send it to a client.",28,SOFT,False,eo(seg(t,3.0,0.5)))
    foot(c,"Verify before filing.",t,3.4)
SC=[S1,S2,S3,S4,S5,S6,S7,S8]
