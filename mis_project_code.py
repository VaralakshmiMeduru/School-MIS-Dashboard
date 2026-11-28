import sys
import streamlit as st
import pandas as pd
import plotly.express as px
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer,Table, TableStyle, Image
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from io import BytesIO
import streamlit_authenticator as stauth
from datetime import datetime
from zoneinfo import ZoneInfo


#----------------------------------------------
#      ***PAGE CONFIGURATION***
#----------------------------------------------

st.set_page_config(page_title="School MIS Dashboard | 2026-27",layout="wide",page_icon="🏫")
st.title("School MIS Dashboard")
st.caption("Academic Year 2026–27")
#---------------------------------------------------------------------------------------
#    ***LOGIN AND COOKIES PASSWORD(IN .toml file FILE TO KEEP AS SECRET FOR SECURITY***
#---------------------------------------------------------------------------------------
config = st.secrets.to_dict()
credentials = config["credentials"]
cookie = config["cookie"]
authenticator = stauth.Authenticate(credentials,cookie["name"], cookie["key"],cookie_expiry_days=cookie["expiry_days"])
#----------------------------------------------
#      ***STYLES***
#----------------------------------------------
styles = getSampleStyleSheet()

caption_style = ParagraphStyle(
    name="Caption",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=9,
    alignment=TA_CENTER,
    textColor=colors.grey,
    spaceBefore=5,
    spaceAfter=10
)

st.markdown("""
<style>

/* Main background */
.stApp {
    background:rgba(135,206,250,0.2);
}
/* Vertical spacing */
[data-testid="stVerticalBlock"] {
    gap: 0.5rem;
}

/* Search input */
div[data-testid="stTextInput"] input {
    background-color:white;
    color: #24445B;
    border: 3px solid #164E78;
    border-radius: 8px;
    padding: 10px;
}

/* Search label */
div[data-testid="stTextInput"] label {
    color: #164E78;
    font-weight: 600;
    
}
/* Selected value area */
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background-color: white;
    color: #164E78;
    border: 1px solid steelblue;
    border-radius: 8px;
    width:200px;
}

/* Selected text */
div[data-testid="stSelectbox"] div[data-baseweb="select"] span {
    color: #164E78;
}

/* Dropdown arrow */
div[data-testid="stSelectbox"] svg {
    fill: #164E78;
}
div[data-testid="stSelectbox"] label {
    color: #164E78;
    font-weight: 600;
    font-size: 15px;
}
/* Column padding */
[data-testid="stHorizontalBlock"] > [data-testid="column"] {
    padding: 10px;
    box-sizing: border-box;
}
[data-testid="stSidebar"] {
    background-color:rgba(22, 78, 120, 0.8);
    padding:5px;
    width:250px !important;
    height:1000px !important;
    }
[data-testid="stSidebar"]>
div:first-child {
    padding:10px 10px 10px 10px;
    
    }
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span{
    color:white;
    
    }
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h4{
    color:#164E78;
    
    }
/* Metric cards */
[data-testid="stMetric"] {
    background-color:#FFFFFF;
    padding: 10px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    width:100%;
    height:90%;
    overflow:hidden;
    box-sizing:border-box;
}
/* Metric labels */
[data-testid="stMetricLabel"] {
    color: #64748B;
    font-size: 28px;
}
/* Metric values */
[data-testid="stMetricValue"] {
    color: midnightblue;
    font-size: 36px;
    font-weight: 700;
}
[data-testid="stPlotlyChart"] {
    background-color:white;
    padding: 5px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    width:100%;
    height:350px;
    overflow:hidden;
    box-sizing:border-box;
    
}
.st-key-attendance_pie_chart div[data-testid="stPlotlyChart"],
.st-key-attendance_pie_chart {
    border: none !important;
    box-shadow: none !important;
    background: transparent !important;
}
div.stButton > button {
    background-color: #164E78;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 8px 20px;
    font-size: 14px;
    font-weight: 600;
    width: 150px;
}

/* Hover effect */
div.stButton > button:hover {
    background-color: steelblue;
    color: white;
    border: 1px solid #164E78;
}

/* Click/focus effect */
div.stButton > button:focus {
    color: white;
    border: 2px solid #164E78;
}
h1 {
    color: #164E78;
    font-size: 28px;
    font-weight: 700;
}
div[data-testid="stCaptionContainer"] {
    color: steelblue;
    font-size: 13px;
    font-weight: 500;
}


/* Dialog content */
div[data-testid="stDialog"] > div {
    background-color: white;
    border-radius: 15px;
    border: 1px solid #164E78;
}

/* Dialog title */
div[data-testid="stDialog"] h2 {
    color: #164E78;
    font-size: 24px;
    font-weight: 700;
}
[data-testid="stExpander"] {
    border: none !important;
    box-shadow: none !important;
}

[data-testid="stExpander"] details {
    border: none !important;
}

.stDownloadButton button {
    background-color:#164E78;
    color:white ;
    border: none;
    border-radius: 8px;
    height: 60px;
    width: 200px;
    font-weight: bold;
}

.stDownloadButton button:hover {
    background-color: lightblue;
    color: white;
}

</style>
""", unsafe_allow_html=True)
#----------------------------------------------
#      ***OVERVIEW PAGE***
#----------------------------------------------    
def overview_page(s_data,t_data):
    st.markdown("""
                <h2 style="
                    color: #164E78;
                    font-size: 34px;
                    font-weight: 800;
                    margin-top:2px;
                ">
                    Overview
                </h2>
                """, unsafe_allow_html=True)
    #------------KPI METRICS---------------------
    col1,col2,col3,col4=st.columns(4)
    col1.metric("👩‍🎓  Students",s_data["Student ID"].nunique())
    col2.metric("👩‍🏫  Teachers",t_data["Teacher ID"].nunique())
    col3.metric("📅  Attendence %",round(s_data["Attendance %"].mean(),2))
    col4.metric("📈  Performance %",round(s_data["Year_Percentage%"].mean(),2))
            
    #-------------CHART1:T1 vs T2 vs T3 PERFORMANCE --------------------------
    term_data=pd.melt(s_data,id_vars=['Student ID'],
                      value_vars=['Term1_Percentage%','Term2_Percentage%','Term3_Percentage%'],
                      var_name='Term',
                      value_name='Percentage') 
    term_avg=term_data.groupby('Term')['Percentage'].mean().reset_index().round(2)
    term_avg["Term"] = term_avg["Term"].replace({"Term1_Percentage%": "Term 1","Term2_Percentage%": "Term 2","Term3_Percentage%": "Term 3"})
    barchart1=px.bar(term_avg,x='Term',y='Percentage',color='Term',text='Percentage',title="Performance by Term")
    barchart1.update_layout(showlegend=False,font_color="midnightblue",autosize=True,margin=dict(l=40,r=20,t=60,b=50),bargap=0.1,height=350)
    barchart1.update_traces(textposition="none", width=0.2)
    barchart1.update_yaxes(range=[0,100],dtick=10)
    #-------------CHART1:T1 vs T2 vs T3 PERFORMANCE --------------------------
    attendence_avg=s_data.groupby('Class')['Attendance %'].mean().reset_index().round(2)
    barchart2=px.bar(attendence_avg,x='Class',y='Attendance %',color='Class',text='Attendance %',title="Attendence by Class")
    barchart2.update_layout(showlegend=False,font_color="midnightblue",autosize=True,margin=dict(l=40,r=20,t=60,b=50),bargap=0.25,height=350)
    barchart2.update_traces(textposition="none",width=0.3)
    barchart2.update_yaxes(range=[0,100],dtick=10)
    col7,col8=st.columns(2)
    with col7:
        st.plotly_chart(barchart1,use_container_width=True)
    with col8:
        st.plotly_chart(barchart2,use_container_width=True)
    col5,col6=st.columns(2)
    with col5:
        student_count=s_data.groupby('Class')['Student ID'].nunique().reset_index()
        student_count.columns=["Class","Students"]
        barchart3=px.bar(student_count,x='Students',y='Class',color='Students',text='Students',title="Class Wise Students")
        barchart3.update_layout(showlegend=False,font_color="midnightblue",autosize=True,margin=dict(l=40,r=20,t=60,b=50),bargap=0.25,height=350)
        barchart3.update_traces(textposition="none",width=0.3)
        barchart3.update_xaxes(dtick=10)
        st.plotly_chart(barchart3,use_container_width=True)
    with col6:   
        subjects=['English','Maths','Science','Arabic','Arts']
        terms=['Term 1','Term 2','Term 3']
        with st.container(border=True):
            st.markdown("### Subject wise Marks in Term")
            for term in terms:
                with st.expander(term):
                    marks = pd.concat([s_data[f'{s} - {term}'] for s in subjects],axis=1)
                    avg_marks = marks.mean().round(2)
                    term_report = pd.DataFrame({"Subjects": subjects,"Marks": avg_marks.values})
                    barchart4=px.bar(term_report,x='Subjects',y='Marks',color='Marks',text='Marks',title="Subject Wise Marks")
                    barchart4.update_layout(showlegend=False,font_color="midnightblue",autosize=True,margin=dict(l=40,r=20,t=60,b=50),bargap=0.25,height=350)
                    barchart4.update_traces(textposition="none",width=0.3)
                    barchart4.update_yaxes(range=[0,100],dtick=10)
                    st.plotly_chart(barchart4,use_container_width=True)
                
#----------------------------------------------
#      ***STUDENTS PAGE***
#----------------------------------------------

def students_page(s_data,p_data):
    st.markdown("""
                <h2 style="
                    color: #164E78;
                    font-size: 34px;
                    font-weight: 800;
                    margin-top:2px;
                ">
                    Student Records
                </h2>
                """, unsafe_allow_html=True)
    col1,col2=st.columns(2)
    columns=['Student ID','Name','Class','Section']
    with col1:
        student_id=st.text_input("Enter Student ID",width=200)
        if st.button("Show Details"):
            searched_student = s_data[s_data["Student ID"].astype(str) == student_id.strip()]
            if not searched_student.empty:
                show_student_details(searched_student.iloc[0],p_data)
            else:
                st.error("Student ID not found")
    with col2:
        sort_order=st.selectbox("Sort Class by",["Ascending","Descending"],width=200)
    sort_student_data=s_data.sort_values(by="Class",ascending=(sort_order=="Ascending"))
    styled_df = (
    sort_student_data[columns]
    .style
    .set_properties(**{
        "background-color": "white",
        "color": "#164E78",
        "border-color": "#D6E4F0",
        "text-align": "center"
    })
    .set_table_styles([
        {
            "selector": "th",
            "props": [
                ("background-color", "#164E78"),
                ("color", "white"),
                ("font-weight", "bold"),
                ("text-align", "center")
            ]
        }
    ])
)

    event=st.dataframe(styled_df,hide_index=True,on_select="rerun",selection_mode="single-row",width=700)
    if event.selection.rows:
        selected_index=event.selection.rows[0]
        selected_student=sort_student_data.iloc[selected_index]
        show_student_details(selected_student,p_data)

@st.dialog("Student Details")
def show_student_details(student,p_data):
    col1,col2=st.columns([1,1],vertical_alignment="top")
    with col1:
        st.title("👧")
        st.title(student["Name"])
        st.caption(f"{student['Student ID']} |" f" {student['Class']} |" f" {student['Section']}")
    with col2:
        attendance=student["Attendance %"]
        if pd.notna(attendance) and 0 <= attendance <= 100:
            piechart1 = px.pie(values=[attendance, 100 - attendance],names=["Attendance", "Remaining"],hole=0.7,
                            color_discrete_sequence=["#4682B4", "#E8EEF4"])
            piechart1.update_traces(textinfo="none")
            piechart1.update_layout(annotations=[ dict(text=f"<b>{attendance:.1f}%</b><br>Attendance",x=0.5, y=0.5,
                                    showarrow=False,font=dict(size=20) )],
                                    showlegend=False, margin=dict(t=10, b=10, l=10, r=10),height=350 )
            st.plotly_chart(piechart1, use_container_width=True,key="attendance_pie_chart")
        else:
            st.warning("Attendance data is unavailable.")
        
    st.subheader("Term-wise Academic Reports")
    subjects=['English','Maths','Science','Arabic','Arts']
    terms=['Term 1','Term 2','Term 3']
    with st.container(border=True):
        st.markdown("### Subject wise Marks in term")
        for term in terms:
            with st.expander(term):
                term_report=pd.DataFrame({"Subjects":list(subjects),"Marks":[student[f'{s} - {term}'] for s in subjects]})
                styled_report = (term_report.style.set_properties(**{
                                                                        "background-color": "white",
                                                                        "color": "#164E78",
                                                                        "border-color": "#D6E4F0",
                                                                        "text-align": "center" })
                                            .set_table_styles([ {
                                                                            "selector": "th",
                                                                            "props": [
                                                                                ("background-color", "#164E78"),
                                                                                ("color", "white"),
                                                                                ("font-weight", "bold"),
                                                                                ("text-align", "center")
                                                                            ] }]))
                st.dataframe(styled_report,hide_index=True)
                barchart2=px.bar(term_report,x='Subjects',y='Marks',text='Marks')
                barchart2.update_traces(width=0.3)
                barchart2.update_layout(showlegend=False,font_color="midnightblue",autosize=True,margin=dict(l=40,r=20,t=60,b=50),bargap=0.25,height=350)
                st.plotly_chart(barchart2,use_container_width=True) 
    parent = p_data[p_data["Student ID"] == student["Student ID"]]
    if not parent.empty:
        selected_parent = parent.iloc[0]
        parent_details=pd.DataFrame({'Field':['Father Name','Mother Name','Contact Number1','Contact Number2','Email','Address'],
                                     'Details':[selected_parent['Father Name'],selected_parent['Mother Name'],
                                                selected_parent['Primary Contact Number'],selected_parent['Secondary Contact Number'],
                                                selected_parent['Parent Email'],selected_parent['Residential Area']]})
        st.subheader("Parent/Guardian Details:")
        st.table(parent_details)
    else:
        st.info("Parent details not available.")
    st.download_button(label="Download Student Report",data=create_report_pdf(student,parent),
                           file_name=f"Student_Report_{student['Student ID']}.pdf",mime="application/pdf" )

#----------------------------------------------
#      ***TEACHER'S PAGE***
#----------------------------------------------    
def teachers_page(t_data):
    st.title("Teachers Record")
    col1,col2=st.columns(2)
    with col1:
        teacher_id=st.text_input("Enter Teacher ID",width=200)
        if st.button("Show Details"):
            searched_teacher = t_data[t_data["Teacher ID"].astype(str) == teacher_id.strip()]
            if not searched_teacher.empty:
                show_teacher_details(searched_teacher.iloc[0])
            else:
                st.error("Teacher ID not found")

    with col2:
        sort_order=st.selectbox("Sort by ID",["Ascending","Descending"],width=200)
    columns=['Teacher ID','Teacher Name']
    sort_teacher_data=t_data.sort_values(by="Teacher ID",ascending=(sort_order=="Ascending"))
    event=st.dataframe(sort_teacher_data[columns],width=700,hide_index=True,on_select="rerun",selection_mode="single-row")
    if event.selection.rows:
        selected_index=event.selection.rows[0]
        selected_teacher=sort_teacher_data.iloc[selected_index]
        show_teacher_details(selected_teacher)

@st.dialog("Teacher Details")
def show_teacher_details(teacher):
    st.title("👧")
    st.title(teacher["Teacher Name"])
    st.caption(f"{teacher['Teacher ID']} |" f" {teacher['Class']} |" f" {teacher['Section']}")
    teacher_details=pd.DataFrame({'Field':['Subject','Email','Contact Number','Room Number','Academic Year'],
                                     'Details':[teacher['Subject'],teacher['Email'],
                                                teacher['Contact Number'],teacher['Room Number'],
                                                teacher['Academic Year']]})
    st.table(teacher_details)
    if st.button("OK"):
        st.rerun()

#----------------------------------------------
#      ***CLASSES AND SECTIONS PAGE***
#----------------------------------------------
def classes_and_sections_page(s_data,t_data):
    total_students=s_data["Student ID"].nunique()
    total_classes=s_data["Class"].nunique()
    total_sections=s_data.groupby(["Class","Section"]).ngroups
    col1,col2,col3=st.columns([1,1,1])
    col1.metric("Total Students",total_students)
    col2.metric("No of Classes",total_classes)
    col3.metric("No of Sections",total_sections)
    classes=sorted(s_data["Class"].unique())
    col4,col5=st.columns([1,3])
    for clas in classes:
        with st.expander(clas):
            class_data=s_data[s_data["Class"]==clas]
            class_teacher=t_data[t_data["Class"]==clas]
            sections=sorted(class_data["Section"].unique())
            for section in sections:
                with st.expander(f"{clas}-{section}"):
                    section_data = class_data[class_data["Section"]==section]
                    teacher = class_teacher.loc[class_teacher["Section"]==section,"Teacher Name"]
                    teacher_name = teacher.iloc[0] if not teacher.empty else "Not Assigned"
                    col1,col2,col3=st.columns(3)
                    with col1:
                        st.title("👧")
                        st.title(teacher_name)
                        st.caption(f"{clas} |" f" {section} | Number of  students:"f" {section_data['Student ID'].nunique()}")
                    with col2:
                        avg_attendance=round(section_data["Attendance %"].mean(),2)
                        piechart1 = px.pie(values=[avg_attendance, 100 - avg_attendance],names=["Attendance", "Remaining"],hole=0.7,
                            color_discrete_sequence=["#4682B4", "#E8EEF4"])
                        piechart1.update_traces(textinfo="none")
                        piechart1.update_layout(annotations=[ dict(text=f"<b>{avg_attendance:.1f}%</b><br>Attendance",x=0.5, y=0.5,
                                    showarrow=False,font=dict(size=20) )],
                                    showlegend=False,height=300, margin=dict(t=10, b=10, l=10, r=10) )
                        st.plotly_chart(piechart1, use_container_width=True,key=f"attendance_{clas}_"f"{section}")
                    with col3:
                        avg_percentage=round(section_data["Year_Percentage%"].mean(),2)
                        piechart2 = px.pie(values=[avg_percentage, 100 - avg_percentage],names=["Year_Percentage", "Remaining"],hole=0.7,
                            color_discrete_sequence=["#4682B4", "#E8EEF4"])
                        piechart2.update_traces(textinfo="none")
                        piechart2.update_layout(annotations=[ dict(text=f"<b>{avg_percentage:.1f}%</b><br>Academics",x=0.5, y=0.5,
                                    showarrow=False,font=dict(size=20) )],
                                    showlegend=False,height=300, margin=dict(t=10, b=10, l=10, r=10) )
                        st.plotly_chart(piechart2, use_container_width=True,key=f"percentage_{clas}_"f"{section}")
                    st.dataframe(section_data[["Student ID","Name","Year_Percentage%","Attendance %"]],width=700,hide_index=True)

#----------------------------------------------
#      ***REPORTS PAGE***
#----------------------------------------------
def Reports_page(s_data,p_data,t_data):
    st.markdown("""
                <h3 style="
                    color: #164E78;
                    font-size: 34px;
                    font-weight: 800;
                    margin-top:2px;
                ">
                    Records center
                </h3>""", unsafe_allow_html=True)
    st.divider()
    st.markdown(""" <h4 style="
                    color: #164E78;
                    font-size: 28px;
                    font-weight: 800;
                    margin-top:2px;
                ">
                    1.Select Records
                </h4>""", unsafe_allow_html=True)
    
    student_columns=['Student ID','Name','Class','Section','Year_Percentage%','Attendance %']
    parent_columns=['Student ID','Student Name','Father Name','Mother Name','Primary Contact Number','Secondary Contact Number']
    teacher_columns=['Teacher ID','Teacher Name','Class','Section','Subject','Email','Contact Number']
    col1,col2,col3=st.columns(3)
    with col1:
        st.download_button(label="Student Record",data=create_pdf("Student Record",s_data,student_columns),file_name="student_record.pdf", mime="application/pdf")
    with col2:
        st.download_button(label="Teacher Record",data=create_pdf("Teacher Record",t_data,teacher_columns),file_name="teacher_record.pdf", mime="application/pdf")
    with col3:
        st.download_button(label="Parent Record",data=create_pdf("Parent Record",p_data,parent_columns),file_name="parent_record.pdf", mime="application/pdf")
    st.divider()
    st.markdown(""" <h4 style="
                        color: #164E78;
                        font-size: 28px;
                        font-weight: 800;
                        margin-top:2px;
                    ">
                        2.Student Performance Report
                    </h4>""", unsafe_allow_html=True)
    col1,=st.columns(1)
    with col1:
        student_id = st.text_input("Enter Student ID", width=200)
    student_id = student_id.strip()
    searched_student = s_data[s_data["Student ID"].astype(str).str.strip() == student_id] if student_id else s_data.iloc[0:0]
    if not searched_student.empty:
        searched_student = searched_student.iloc[0]
        student_parent = p_data[p_data["Student ID"].astype(str).str.strip() == student_id]
        report = create_report_pdf(searched_student, student_parent)
        st.download_button(label="Download Student Report",data=report,file_name=f"Student_Report_{student_id}.pdf",mime="application/pdf" )

#----------------------------------------------
#      ***PDF FILES***
#----------------------------------------------
def create_pdf(title,record_data,columns): 
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer,pagesize=landscape(A4),rightMargin=25,leftMargin=25,topMargin=25,bottomMargin=25)
    styles = getSampleStyleSheet()
    story = []
    story.append(Paragraph(title, styles["Title"]))
    story.append(Spacer(1, 20))
    d_data=record_data[columns].copy()
    d_data.insert(0, "S.No", range(1, len(d_data) + 1))
    data= [d_data.columns.tolist()] +d_data.values.tolist()
    table=Table(data,repeatRows=1)
    table.setStyle(TableStyle([('GRID',(0,0),(-1,-1),1,colors.black),
                               ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1F4E78')),
                               ('TEXTCOLOR',(0,0),(-1,0),colors.white),
                               ('ALIGN',(0,0),(-1,-1),'CENTER'),
                               ('FONTNAME',(0,0),(-1,0),"Helvetica-Bold"),
                               ('TOPPADDING',(0,0),(-1,-1),7),
                               ('BOTTOMPADDING',(0,0),(-1,-1),7)]))
    story.append(table)
    doc.build(story)
    buffer.seek(0)
    return buffer
def create_report_pdf(s_data,p_data):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer,pagesize=A4,rightMargin=25,leftMargin=25,topMargin=25,bottomMargin=25)
    styles = getSampleStyleSheet()
    story = []
    story.append(Paragraph(f"{s_data['Name']}", styles["Title"]))
    story.append(Paragraph(f"{s_data['Class']} | {s_data['Section']}", caption_style))    
    attendance=s_data["Attendance %"]
    piechart1 = px.pie(values=[attendance, 100 - attendance],names=["Attendance", "Remaining"],hole=0.7,
                            color_discrete_sequence=["#4682B4", "#E8EEF4"])
    piechart1.update_traces(textinfo="none")
    piechart1.update_layout(annotations=[ dict(text=f"<b>{attendance:.1f}%</b><br>Attendance",x=0.5, y=0.5,
                                    showarrow=False,font=dict(size=20) )],
                                    showlegend=False,height=280, margin=dict(t=10, b=10, l=10, r=10) )
    img_bytes=piechart1.to_image(format='png',scale=2)
    chart=Image(BytesIO(img_bytes),width=200,height=80)
    story.append(chart)
    story.append(Spacer(1, 10))
    subjects=['English','Maths','Science','Arabic','Arts']
    terms=['Term 1','Term 2','Term 3']
    for term in terms:
        story.append(Paragraph(f"{term} Marks", styles["Normal"]))
        term_report=pd.DataFrame({"Subjects":list(subjects),"Marks":[s_data[f'{s} - {term}'] for s in subjects]})
        term_report = [term_report.columns.tolist()] + term_report.values.tolist()
        table=Table(term_report,colWidths=[200, 100],rowHeights=20)
        table.setStyle(TableStyle([('GRID',(0,0),(-1,-1),1,colors.black),
                               ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1F4E78')),
                               ('TEXTCOLOR',(0,0),(-1,0),colors.white),
                               ('ALIGN',(0,0),(-1,-1),'LEFT'),
                               ('FONTNAME',(0,0),(-1,0),"Helvetica-Bold"),
                               ('TOPPADDING',(0,0),(-1,-1),7),
                               ('BOTTOMPADDING',(0,0),(-1,-1),7)]))
        story.append(table)
    story.append(Spacer(1, 20))
    if p_data.empty:
        story.append(Paragraph("Parent details not available.",styles["Normal"]))
    else:
        parent_details=[['Fields','Details'],
                    ['Father Name',p_data['Father Name'].iloc[0]],
                    ['Mother Name',p_data['Mother Name'].iloc[0]],
                    ['Contact Number1',p_data['Primary Contact Number'].iloc[0]],
                    ['Contact Number2',p_data['Secondary Contact Number'].iloc[0]],
                    ['Email',p_data['Parent Email'].iloc[0]],
                    ['Address',p_data['Residential Area'].iloc[0]]]
        story.append(Paragraph("Parent/Guardian Details:",styles["Normal"]))
        table=Table(parent_details,colWidths=[150, 150])
        table.setStyle(TableStyle([('GRID',(0,0),(-1,-1),1,colors.black),
                               ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1F4E78')),
                               ('TEXTCOLOR',(0,0),(-1,0),colors.white),
                               ('ALIGN',(0,0),(-1,-1),'LEFT'),
                               ('FONTNAME',(0,0),(-1,0),"Helvetica-Bold"),
                               ('TOPPADDING',(0,0),(-1,-1),7),
                               ('BOTTOMPADDING',(0,0),(-1,-1),7)]))
        story.append(table)
    doc.build(story)
    buffer.seek(0)
    return buffer

        
#----------------------------------------------
#      ***SETTINGS PAGE***
#----------------------------------------------

def settings_page(s_data,p_data,t_data):
    st.markdown("""
                <h3 style="
                    color: #164E78;
                    font-size: 34px;
                    font-weight: 800;
                    margin-top:2px;
                ">
                    ⚙️ Application Settings
                </h3>""", unsafe_allow_html=True)
 
    st.subheader("General Information")
    col1, col2 = st.columns(2)
    with col1:
        st.text_input( "Application Name",value="School MIS Dashboard",disabled=True,width=250)
        st.text_input("School Name",value="ABC International School",disabled=True,width=250)
    with col2:
        st.text_input("Application Version",value="1.0.0",disabled=True,width=250)
        st.text_input( "Academic Year",value="2026-2027",disabled=True,width=250 )
    st.divider()
    st.subheader("Data Management")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Students", s_data["Student ID"].nunique(),width=200)
    with col2:
        st.metric("Total Parents", p_data["Student ID"].nunique(),width=200)
    with col3:
        st.metric("Total Teachers", t_data["Teacher ID"].nunique(),width=200)
    st.divider()
    st.subheader("Display Preferences")
    date_format = st.selectbox( "Date Format",["DD-MM-YYYY", "MM-DD-YYYY", "YYYY-MM-DD"],width=250 )  
    if st.button("Save Preferences"):
        st.session_state["saved_date_format"] = date_format
        st.success("saved successfully!")
def missing_data_update(student_data, teacher_data, parent_data):
    
    # Check missing values
    required_columns = ["Student ID", "Name", "Class", "Section"]
    
    parent_required_columns = [
        "Student ID", "Student Name", "Class", "Section",
        "Father Name", "Mother Name", "Primary Contact Number",
        "Secondary Contact Number", "Parent Email"
    ]
    
    student_missing_mask = student_data[required_columns].isna().any(axis=1)
    teacher_missing_mask = teacher_data.isna().any(axis=1)
    parent_missing_mask = parent_data[parent_required_columns].isna().any(axis=1)
    
    
    # STUDENT DATA
    if student_missing_mask.any():
    
        if st.button("Update Student Missing Data"):
    
            student_data["Record Status"] = "Complete"
            student_data["Missing Fields"] = ""
    
            student_data.loc[student_missing_mask, "Record Status"] = "Action Required"
    
            student_data.loc[student_missing_mask, "Missing Fields"] = (
                student_data.loc[student_missing_mask, required_columns]
                .isna()
                .apply(lambda row: ", ".join(row.index[row]), axis=1)
            )
    
            missing_records = student_data[student_missing_mask].copy()
    
            missing_records.to_excel("student_missing_records.xlsx", index=False)
    
            st.success("Student missing records exported successfully!")
    
    else:
        st.success("Student records: All good!")
    
    
    # TEACHER DATA
    if teacher_missing_mask.any():
    
        if st.button("Update Teacher Missing Data"):
    
            teacher_data["Record Status"] = "Complete"
            teacher_data["Missing Fields"] = ""
    
            teacher_data.loc[teacher_missing_mask, "Record Status"] = "Action Required"
    
            teacher_data.loc[teacher_missing_mask, "Missing Fields"] = (
                teacher_data.loc[teacher_missing_mask]
                .drop(columns=["Record Status", "Missing Fields"], errors="ignore")
                .isna()
                .apply(lambda row: ", ".join(row.index[row]), axis=1)
            )
    
            teacher_missing_records = teacher_data[teacher_missing_mask].copy()
    
            teacher_missing_records.to_excel("teacher_missing_records.xlsx", index=False)
    
            st.success("Teacher missing records exported successfully!")
    
    else:
        st.success("Teacher records: All good!")
    
    
    # PARENT DATA
    if parent_missing_mask.any():
    
        if st.button("Update Parent Missing Data"):
    
            parent_data["Record Status"] = "Complete"
            parent_data["Missing Fields"] = ""
    
            parent_data.loc[parent_missing_mask, "Record Status"] = "Action Required"
    
            parent_data.loc[parent_missing_mask, "Missing Fields"] = (
                parent_data.loc[parent_missing_mask, parent_required_columns]
                .isna()
                .apply(lambda row: ", ".join(row.index[row]), axis=1)
            )
    
            parent_missing_records = parent_data[parent_missing_mask].copy()
    
            parent_missing_records.to_excel("parent_missing_records.xlsx", index=False)
    
            st.success("Parent missing records exported successfully!")
    
    else:
        st.success("Parent records: All good!")
    

#----------------------------------------------
#      ***EXTRACTING DATA***
#----------------------------------------------
@st.cache_data
def extracting_data():    
    student_data=pd.read_excel("student_performance_1000_students-1.xlsx")
    teacher_data=pd.read_excel("student_parent_and_class_teacher_details.xlsx",sheet_name="Class Teacher Details")
    parent_data=pd.read_excel("student_parent_and_class_teacher_details.xlsx",sheet_name="Student Parent Details")
    # calculating the term-wise marks and attendance
    term1_sub=["English - Term 1","Maths - Term 1","Arts - Term 1","Arabic - Term 1","Science - Term 1"]
    student_data["Term1_Total"]=student_data[term1_sub].sum(axis=1, min_count=5)
    student_data["Term1_Percentage%"]=student_data["Term1_Total"]/5
    term2_sub=['English - Term 2','Maths - Term 2','Arts - Term 2','Arabic - Term 2','Science - Term 2']
    student_data["Term2_Total"]=student_data[term2_sub].sum(axis=1, min_count=5)
    student_data["Term2_Percentage%"]=student_data["Term2_Total"]/5
    term3_sub=['English - Term 3','Maths - Term 3','Arts - Term 3','Arabic - Term 3','Science - Term 3']
    student_data["Term3_Total"]=student_data[term3_sub].sum(axis=1, min_count=5)
    student_data["Term3_Percentage%"]=student_data["Term3_Total"]/5
    year_percentage=["Term1_Percentage%","Term2_Percentage%","Term3_Percentage%"]
    student_data["Year_Percentage%"] = student_data[year_percentage].mean(axis=1)
    missing_any_term = student_data[year_percentage].isna().any(axis=1)
    student_data.loc[missing_any_term, "Year_Percentage%"] = pd.NA
    student_data["Year_Percentage%"] = student_data["Year_Percentage%"].round(2)
    student_data["Performance"] = "Not Available"
    valid_year_percentage = student_data["Year_Percentage%"].notna()
    student_data.loc[valid_year_percentage, "Performance"] = "Needs Improvement"
    student_data.loc[
        valid_year_percentage & (student_data["Year_Percentage%"] >= 70),
        "Performance"
    ] = "Good"
    student_data.loc[
        valid_year_percentage & (student_data["Year_Percentage%"] >= 75),
        "Performance"
    ] = "Excellent"
    
    student_data["Result"] = "Not Available"
    student_data.loc[valid_year_percentage, "Result"] = "Fail"
    student_data.loc[
        valid_year_percentage & (student_data["Year_Percentage%"] >= 70),
        "Result"
    ] = "Pass"
    
    student_data["Attendance_Status"] = "Not Available"
    valid_attendance = student_data["Attendance %"].notna()
    student_data.loc[valid_attendance, "Attendance_Status"] = "Satisfactory"
    student_data.loc[
        valid_attendance & (student_data["Attendance %"] < 70),
        "Attendance_Status"
    ] = "Low Attendance"
    
    return student_data, teacher_data, parent_data

#------------------------------------------------------------------------
#      ***LOGIN PAGE AND MAIN PAGE AFTER SUCCESSFULL LOGIN***
#------------------------------------------------------------------------
@st.dialog("Welcome!")
def welcome_dialog():
    st.success("Login successful!")
    st.write("Welcome to School MIS Dashboard.")
    st.caption("Academic Year 2026–27")
    if st.button("Go to Dashboard", use_container_width=True):
        st.session_state["show_welcome"] = False
        st.rerun()


col1, col2, col3 = st.columns([1.5, 2, 1.5])
with col2:
    authenticator.login()    
if st.session_state["authentication_status"]:
    if "login_time" not in st.session_state:
        st.session_state["login_time"] = datetime.now(ZoneInfo("Asia/Dubai"))
        st.session_state["show_welcome"] = True
    if st.session_state["show_welcome"]:
        welcome_dialog()
    student_data, teacher_data, parent_data = extracting_data()
    with st.sidebar:
        st.subheader("MAIN MENU")
        menu=st.radio("Navigation",
                      ["🏫Overview","👨‍🎓Students","👩‍🏫Teachers","🏛Classes & Sections","📑Reports","📝missing data","⚙Settings"],
                      label_visibility="collapsed")
        dubai_time = datetime.now(ZoneInfo("Asia/Dubai"))
        st.sidebar.write("## 🕒 Date & Time")
        st.sidebar.write( dubai_time.strftime("%d-%m-%Y"))
        st.sidebar.write( dubai_time.strftime("%I:%M:%S %p"))
        st.sidebar.markdown("<div style='height: 40px;'></div>", unsafe_allow_html=True)
        username = st.session_state.get("username")
        if username:
            user_details = credentials["usernames"][username]
            st.sidebar.markdown("### Account")
            st.sidebar.write(f"Role: {user_details['name']}")
            st.sidebar.write(f"Username: {username}")
        login_time = st.session_state["login_time"]
        st.sidebar.caption("Login Time: " +login_time.strftime("%d-%m-%Y %I:%M %p"))
        authenticator.logout("Logout","sidebar")
    if menu=="🏫Overview":
        overview_page(student_data,teacher_data)
    elif menu=="👨‍🎓Students":
        students_page(student_data,parent_data)
    elif menu=="👩‍🏫Teachers":
        teachers_page(teacher_data)
    elif menu=="🏛Classes & Sections":
        st.title("Classes & Sections")
        classes_and_sections_page(student_data,teacher_data)
    elif menu=="📑Reports":
        Reports_page(student_data,parent_data,teacher_data)
    elif menu=="📝missing data":
        missing_data_update(student_data, teacher_data, parent_data)
    elif menu=="⚙Settings":
        settings_page(student_data,parent_data,teacher_data)

elif st.session_state["authentication_status"] is False:
    st.session_state.pop("login_time", None)
    col1, col2, col3 = st.columns([1.5, 2, 1.5])
    with col2:
        st.error("Incorrect username or password.")
elif st.session_state["authentication_status"] is None:
    st.session_state.pop("login_time", None)
    col1, col2, col3 = st.columns([1.5, 2, 1.5])
    with col2:
        st.warning("Please enter your credentials.")    

        
        
    

