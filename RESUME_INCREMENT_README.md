# Resume Auto-Increment Setup Instructions

## What This Does

The script now automatically:
1. **Increments candidate details** on each run:
   - Name: Robert Smith → Robert Smith1 → Robert Smith2 → ...
   - Phone: 9482107876 → 9482107877 → 9482107878 → ...
   - Email: smith1k8996@gmail.com → smith1k8997@gmail.com → smith1k8998@gmail.com → ...

2. **Modifies the resume** before upload with new details
3. **Uploads 2 resumes**:
   - Existing resume (duplicate detection test)
   - Modified new resume (unique candidate)

## Setup Steps

### Step 1: Create Word Template (ONE-TIME SETUP)

**Option A: Convert PDF to Word (Recommended)**
1. Open: `C:\Users\13407\Downloads\4406_3994104_Resume_1119202552114.pdf` in Microsoft Word
2. Word will convert it automatically
3. Save As: `C:\Users\13407\Downloads\4406_3994104_Resume_Template.docx`
4. **Important**: Make sure the file contains:
   - Text "Robert Smith" (will be replaced with Robert Smith1, Robert Smith2, etc.)
   - Text "9482107876" (will be replaced with incremented phone)
   - Text "smith1k8996@gmail.com" (will be replaced with incremented email)

**Option B: Use Basic Template**
- The script created a basic template at: `4406_3994104_Resume_Template.docx`
- You can use this if the PDF conversion doesn't work
- Edit it to match your resume format

### Step 2: Verify Files Exist

Check these files are in place:
```
C:\Users\13407\Downloads\
├── 4406_3994104_Resume_Template.docx     (NEW - Word template for modification)
├── 4406_3994104_Resume_1119202552114.pdf (EXISTS - Original PDF)
└── KalyanKumarGalipelli_1110202565129.pdf (EXISTS - For duplicate test)

C:\Users\13407\
└── resume_counter.txt (AUTO-CREATED - tracks increment number)
```

### Step 3: Run the Script

```powershell
cd C:\Users\13407
python "Add new candidate.py"
```

## How It Works

### First Run (Counter = 1)
- Reads counter from `resume_counter.txt` → 1
- Modifies Word document:
  - Robert Smith → **Robert Smith1**
  - 9482107876 → **9482107877**
  - smith1k8996@gmail.com → **smith1k8997@gmail.com**
- Saves as: `Resume_Robert_Smith1_20251209123045.docx`
- Uploads the modified resume
- Updates form fields with new values
- Increments counter to 2

### Second Run (Counter = 2)
- Reads counter → 2
- Modifies Word document:
  - Robert Smith → **Robert Smith2**
  - 9482107876 → **9482107878**
  - smith1k8996@gmail.com → **smith1k8998@gmail.com**
- Saves as: `Resume_Robert_Smith2_20251209153022.docx`
- Uploads and processes
- Increments counter to 3

### And so on...

## Files Created on Each Run

Each execution creates:
1. Modified resume: `Resume_Robert_SmithN_TIMESTAMP.docx`
2. Test reports in `test_reports/` folder
3. Screenshots: `TC001_*.png`, `TC002_*.png`, `TC003_*.png`

## Counter Management

### Check Current Counter
```powershell
Get-Content C:\Users\13407\resume_counter.txt
```

### Reset Counter to 1
```powershell
Set-Content C:\Users\13407\resume_counter.txt "1"
```

### Set Counter to Specific Number
```powershell
Set-Content C:\Users\13407\resume_counter.txt "50"
```

## Troubleshooting

### Issue: "Template resume file not found"
**Solution**: Create the Word template as described in Step 1

### Issue: Resume details not changing
**Solution**: 
1. Open `4406_3994104_Resume_Template.docx`
2. Verify it contains the exact text:
   - "Robert Smith"
   - "9482107876"
   - "smith1k8996@gmail.com"
3. If using tables/formatting, text replacement might not work
4. Convert to plain text format or use simple formatting

### Issue: Counter not incrementing
**Solution**: 
1. Check if `resume_counter.txt` exists
2. Verify it contains a number
3. Check file permissions

### Issue: Word modification fails
**Solution**:
- Script will fall back to PDF mode
- Will still create unique resume copies
- Form fields will be updated manually

## For Jenkins/Automated Runs

The script works perfectly with Jenkins:
- Counter persists between runs
- Each daily run creates unique candidate
- No manual intervention needed
- Counter file location: `C:\Users\13407\resume_counter.txt`

## Example Output

```
📄 Step 3: Preparing and uploading modified resume...
   📊 Resume Counter: 5
   👤 Name: Robert Smith5
   📞 Phone: 9482107881
   📧 Email: smith1k9001@gmail.com
   📝 Using DOCX template for modification
   ✅ Modified resume created: Resume_Robert_Smith5_20251209164532.docx
   ✅ Counter incremented to 6 for next run
   📤 Uploading: Resume_Robert_Smith5_20251209164532.docx
✅ Resume uploaded successfully
```

## Important Notes

1. **Keep the Template**: Never delete `4406_3994104_Resume_Template.docx`
2. **Counter File**: The counter persists across runs - this is intentional
3. **Cleanup**: Old resume files stay in Downloads folder - clean up periodically
4. **Daily Runs**: Each run auto-increments - perfect for daily automation
5. **Two Resumes**: Script uploads both:
   - Resume 1 (TC002): KalyanKumarGalipelli for duplicate detection
   - Resume 2 (TC003): Modified Robert SmithN for new candidate

## Benefits

✅ **No Duplicates**: Each run creates unique candidate  
✅ **Fully Automated**: No manual resume editing needed  
✅ **Trackable**: Counter shows how many times script ran  
✅ **Jenkins-Ready**: Perfect for scheduled daily runs  
✅ **Professional**: Increments logically (Smith1, Smith2, etc.)  
✅ **Form-Updated**: Both resume and form fields get updated  
