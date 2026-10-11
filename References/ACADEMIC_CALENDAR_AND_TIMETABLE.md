# Academic Calendar & Class Timetable Reference — IML302

> **Source Repositories:**  
> 1. 📅 **UiTM Academic Calendar Repo:** [`D:\RepoTools\GitHub\uitm-systems\uitm-academic-calendar`](file:///D:/RepoTools/GitHub/uitm-systems/uitm-academic-calendar)  
> 2. 🕒 **UiTM Timetable Repo:** [`D:\RepoTools\GitHub\uitm-systems\uitm-timetable`](file:///D:/RepoTools/GitHub/uitm-systems/uitm-timetable)  
>  
> **Course:** Digital Reference and Information Analytics (IML302)  
> **Class / Group:** KCDIM1445E (Diploma in Library Informatics — CDIM144)  
> **Campus:** UiTM Cawangan Kedah, Kampus Sungai Petani (Campus Code: `K`)  
> **Semester:** 20264 (October 2026 – February 2027)  

---

## 1. 📅 UiTM Academic Calendar Integration

All official academic session milestones, lecture blocks, semester breaks, and examination windows are maintained by and referenced directly from the **UiTM Academic Calendar** capability module:
* **Local Repo Path:** `D:\RepoTools\GitHub\uitm-systems\uitm-academic-calendar`
* **Official HEA Source:** [UiTM HEA Academic Calendar](https://hea.uitm.edu.my/index.php/calendars/academic-calendar)
* **Campus Classification:** **Group A** (State of Kedah, Kelantan, Terengganu, Johor — Sunday to Thursday academic week)

### Semester 20264 Timeline Structure (Group A — Kedah)

| Academic Phase | Weeks | Target Duration | Key Course Milestones (IML302) |
|:---|:---:|:---:|:---|
| **Lectures (Part 1)** | **Week 1 – Week 7** | 7 Weeks | • Week 1–2: Course Orientation & Entrance Survey<br>• Week 3: Individual Assignment Briefing<br>• **Week 6: Individual Assignment Due (30%)**<br>• Week 7: Group Project Briefing |
| **Mid-Semester Break** | — | 1 Week | Independent research & project data collection |
| **Lectures (Part 2)** | **Week 8 – Week 14** | 7 Weeks | • Week 8–10: 7 Layers Social Media Analytics Labs<br>• Week 11: Final Test Revision & Consultation<br>• **Week 12: Final Test (2h F2F, 30%)** & Exit Survey<br>• Week 13: Group Project Consultation<br>• **Week 14: Group Project Report (30%) & Presentation (10%)** |
| **Revision Week** | **Week 15** | 1 Week | Final preparation & semester wrap-up |
| **Examination Period** | **Week 16 – Week 17** | 2 Weeks | *No central final exam for IML302* (Completed in Week 12) |

### Programmatic Querying via `uitm-academic-calendar`
To fetch or inspect normalized calendar entries directly from the calendar module:
```bash
# In D:\RepoTools\GitHub\uitm-systems\uitm-academic-calendar
npm run calendar:overview -- --group A
npm run calendar:entries -- --group A --semester-code 20264
```

---

## 2. 🕒 Official Class Timetable Integration

All class scheduling, venue room allocations, and instructional delivery modes are sourced directly from the **UiTM Timetable** repository:
* **Local Repo Path:** `D:\RepoTools\GitHub\uitm-systems\uitm-timetable`
* **Data Source:** `web/public/api/groups/K.json` and SQLite database `v_timetable`
* **Group Identifier:** `KCDIM1445E` | **Campus:** `K` (Sungai Petani, Kedah)

### Weekly Schedule for Group KCDIM1445E

#### 📖 IML302: Digital Reference and Information Analytics
* **Lecturer:** Sharunizam Bin Shari, Ph. D. (Office: A2-1023)
* **Weekly Class Slots:**

| Day | Time | Duration | Room / Venue | Mode / Activity |
|:---:|:---:|:---:|:---:|:---|
| **MONDAY** | **10:00 AM – 12:00 PM** | 2 Hours | **TEC1** | **Face-to-Face** (Lecture & Practical Lab) |
| **MONDAY** | **04:00 PM – 05:00 PM** | 1 Hour | **BLENDED** | **Online Guided** (Tutorial & Blended Learning) |

#### 💼 ENT300: Fundamentals of Entrepreneurship *(Corequisite Course)*
* **Lecturer:** Madam Nor Amira bte Mohd Ali
* **Weekly Class Slots:**

| Day | Time | Duration | Room / Venue | Mode / Activity |
|:---:|:---:|:---:|:---:|:---|
| **SUNDAY** | **02:00 PM – 04:00 PM** | 2 Hours | **Kabin 3** | **Face-to-Face** (Lecture) |
| **THURSDAY** | **10:00 AM – 11:00 AM** | 1 Hour | **BLENDED** | **Online Guided** (Tutorial) |

---

### Programmatic Timetable Querying
To inspect or extract live timetable schedules directly from `uitm-timetable`:
```javascript
// Querying via D:\RepoTools\GitHub\uitm-systems\uitm-timetable
const fs = require('fs');
const data = JSON.parse(fs.readFileSync('D:/RepoTools/GitHub/uitm-systems/uitm-timetable/web/public/api/groups/K.json', 'utf8'));

// Filter for IML302 and Group KCDIM1445E
const iml302Slots = data['IML302'].filter(item => item.group === 'KCDIM1445E');
console.log('IML302 Schedule:', iml302Slots);
```

---

*Academic Calendar & Timetable reference document for IML302 | UiTM Cawangan Kedah*
