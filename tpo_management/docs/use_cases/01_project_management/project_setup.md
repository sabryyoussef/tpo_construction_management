# Use Case: Creating and Setting Up a TPO Project

## Overview
This use case covers the initial setup of a TPO project, including project creation, team assignment, and configuration for the complete document management cycle.

## Business Context
Before any construction work begins, a project must be properly configured in the system with all necessary information, team members, and project parameters.

## Prerequisites
- User has access to TPO Management module
- User has appropriate permissions (Project Manager or TPO Manager)
- Client/Partner record exists in Odoo

## Use Case 1.1: Create a New TPO Project

### Scenario
A project manager needs to create a new construction project called "Al-Riyadh Tower" for client "ABC Construction Company" and set up the project team.

### Steps

#### Step 1: Navigate to Projects
1. Log in to Odoo
2. Click on **TPO Management** in the main menu
3. Click on **Projects** from the TPO Management menu
4. You will see the Projects list view

#### Step 2: Create New Project
**Option A: Create from Template (Recommended)**
1. Click the **Create from Template** button in the project form header
2. Select a template from the dropdown
3. Fill in the project name and client
4. Choose what to copy from template (team, phase, document control)
5. Click **Create Project**

**Option B: Create Manually**
1. Click the **Create** button (or press `Ctrl+N`)
2. The project form will open

#### Step 3: Fill Basic Project Information
1. **Project Code**: This is auto-generated based on configured code rules (e.g., `TPO-0001` or `2025-ABC-RES-001`) - DO NOT EDIT
   - Code format can be customized via **Project Code Rules** menu
   - Supports placeholders: {YEAR}, {CLIENT_CODE}, {TYPE}, {SEQUENCE}
2. **Project Name**: Enter `Al-Riyadh Tower`
3. **Client**: Click the search icon and select `ABC Construction Company`
   - If client doesn't exist, create it first via Contacts
4. **Project**: (Optional) Link to standard Odoo project if applicable
5. **Template**: (Read-only) Shows which template was used if created from template

#### Step 4: Set Project Phase
1. **Current Phase**: Select from dropdown:
   - `Pre-Execution & Planning` (default for new projects)
   - `Execution & Monitoring`
   - `Financial & Closure`

#### Step 5: Set Project Timeline
1. **Start Date**: Click calendar icon and select project start date (e.g., `2025-01-15`)
2. **End Date**: Select expected completion date (e.g., `2026-12-31`)
3. **Handover Date**: Leave blank until project completion

#### Step 6: Assign Project Team
1. **Project Manager**: Select from user dropdown (e.g., `Ahmed Ali`)
   - This person oversees the entire project
2. **Technical Office Engineer**: Select engineer (e.g., `Mohammed Hassan`)
   - Responsible for technical documents and drawings
3. **Site Engineer**: Select site engineer (e.g., `Omar Ibrahim`)
   - Manages site-related documents (RFIs, ITRs)
4. **Document Controller**: Select document controller (e.g., `Sara Ahmed`)
   - Manages correspondence and document logs

#### Step 7: Configure Document Control
1. **Document Control Code**: Enter prefix for document naming (e.g., `ART` for Al-Riyadh Tower)
   - This will be used in naming conventions like: `ART-SD-ARCH-01`
   - Format: `[Project Code]-[Document Type]-[Discipline]-[Revision]`

#### Step 8: Save Project
1. Click **Save** button (or press `Ctrl+S`)
2. Project code is automatically assigned
3. You will see the project form with additional tabs

### Expected Result
- Project is created with auto-generated code
- Project appears in Projects list
- All assigned team members are visible
- Project is ready for document management

---

## Use Case 1.2: Update Project Phase

### Scenario
As the project progresses from planning to execution, the project manager needs to update the current phase.

### Steps

#### Step 1: Open Project
1. Navigate to **TPO Management > Projects**
2. Search for and open the project you want to update

#### Step 2: Change Phase
1. Click on the **Current Phase** field
2. Select the new phase:
   - `Pre-Execution & Planning` → `Execution & Monitoring`
   - `Execution & Monitoring` → `Financial & Closure`
3. Click **Save**

### Expected Result
- Project phase is updated
- System can filter documents by phase
- Relevant menus and workflows become available

---

## Use Case 1.3: View Project Document Summary

### Scenario
A project manager wants to see a quick overview of all documents related to a project.

### Steps

#### Step 1: Open Project
1. Navigate to **TPO Management > Projects**
2. Open the desired project

#### Step 2: View Documents Summary Tab
1. Click on the **Documents Summary** tab
2. View the document counts:
   - **BOQs**: Number of Bill of Quantities
   - **Shop Drawings**: Number of shop drawings
   - **RFIs**: Number of Requests for Information
   - **ITRs**: Number of Inspection & Test Requests
   - **Change Orders**: Number of change orders
   - **Payment Applications**: Number of payment applications

#### Step 3: Access Documents via Smart Buttons
1. Click on any count number to see the list of documents
2. Use the action buttons in the header:
   - **BOQs** button → Opens BOQ list filtered to this project
   - **Shop Drawings** button → Opens shop drawings list
   - **RFIs** button → Opens RFI list

### Expected Result
- Quick overview of all project documents
- Easy navigation to specific document types
- Real-time document counts

---

## Use Case 1.4: Archive or Deactivate a Project

### Scenario
A project is completed or cancelled and needs to be archived (hidden from active view but kept for reference).

### Steps

#### Step 1: Open Project
1. Navigate to **TPO Management > Projects**
2. Open the project to archive

#### Step 2: Deactivate Project
1. Click on the **Active** checkbox to uncheck it
2. Click **Save**

### Expected Result
- Project is hidden from default list view
- Can be viewed by adding "Active = False" filter
- All documents remain accessible
- Historical data is preserved

---

## Use Case 1.5: Search and Filter Projects

### Scenario
A user needs to find specific projects among many active projects.

### Steps

#### Step 1: Use Search Bar
1. Navigate to **TPO Management > Projects**
2. In the search bar, type:
   - Project name: `Al-Riyadh`
   - Project code: `TPO-0001`
   - Client name: `ABC Construction`

#### Step 2: Apply Filters
1. Click the **Filters** button
2. Select from predefined filters:
   - **My Projects**: Shows projects where you are assigned
   - **Active Projects**: Shows only active projects
   - **By Phase**: Filter by current phase
3. Or create custom filter:
   - Click **Add Custom Filter**
   - Select field (e.g., `Project Manager`)
   - Select operator (e.g., `is equal to`)
   - Select value
   - Click **Apply**

#### Step 3: Use Group By
1. Click **Group By** button
2. Group projects by:
   - Project Phase
   - Project Manager
   - Client
   - Start Date

### Expected Result
- Easy project discovery
- Organized view of projects
- Efficient navigation

---

## Use Case 1.6: Create Project from Template

### Scenario
A project manager needs to create multiple similar projects and wants to use a template to speed up the process.

### Steps

#### Step 1: Create or Select Template
1. Navigate to **TPO Management > Project Templates**
2. Either:
   - Select an existing template, or
   - Create a new template with common project settings

#### Step 2: Create Project from Template
1. Navigate to **TPO Management > Projects**
2. Click **Create** button
3. Click **Create from Template** button in the form header
4. A wizard will open

#### Step 3: Fill Template Wizard
1. **Template**: Select the template to use
2. **Project Name**: Enter the new project name
3. **Client**: Select the client for this project
4. **Related Project**: (Optional) Link to Odoo project
5. **Options**:
   - ✓ **Copy Team Members**: Copy default team from template
   - ✓ **Copy Document Control Code**: Use template's document control code
   - ✓ **Apply Default Phase**: Set phase from template

#### Step 4: Create Project
1. Click **Create Project** button
2. Project is created with all template settings applied
3. You can modify any fields after creation

### Expected Result
- Project created quickly with pre-filled information
- Consistent project setup across similar projects
- Time saved in project creation

---

## Use Case 1.7: Duplicate/Clone a Project

### Scenario
A project manager needs to create a similar project based on an existing one.

### Steps

#### Step 1: Open Project to Clone
1. Navigate to **TPO Management > Projects**
2. Open the project you want to duplicate

#### Step 2: Start Duplication
1. Click the **Duplicate** button in the form header
2. A wizard will open

#### Step 3: Configure Clone Options
1. **Project to Clone**: (Read-only) Shows the source project
2. **New Project Name**: Enter name for the new project (default: "[Original Name] (Copy)")
3. **New Client**: Select client (defaults to original client)
4. **Clone Options**:
   - ✓ **Copy Team Members**: Copy all team assignments
   - ✓ **Copy Phase**: Copy current phase
   - ☐ **Copy Dates**: Copy start/end dates (usually unchecked)
   - ✓ **Copy Document Control Code**: Copy document control settings

#### Step 4: Create Duplicate
1. Click **Duplicate** button
2. New project is created with selected settings
3. A new project code is automatically generated

### Expected Result
- New project created based on existing one
- Selected information copied automatically
- Ready for customization

---

## Use Case 1.8: Bulk Update Projects

### Scenario
A project manager needs to update the phase or team members for multiple projects at once.

### Steps

#### Step 1: Select Projects
1. Navigate to **TPO Management > Projects**
2. Select multiple projects using checkboxes
3. You can use "Select All" if needed

#### Step 2: Bulk Update Phase
1. With projects selected, use the action menu or:
   - Right-click and select **Bulk Update Phase**
2. A wizard opens showing selected projects
3. Select the new phase from dropdown
4. Click **Apply**

#### Step 3: Bulk Update Team Members
1. Select projects
2. Use action menu to open **Bulk Update Team** wizard
3. Select team members to assign:
   - Project Manager
   - Technical Office Engineer
   - Site Engineer
   - Document Controller
4. Click **Apply**

#### Step 4: Bulk Archive/Unarchive
1. Select projects to archive
2. Use action menu to **Archive Projects**
3. Or select archived projects and use **Unarchive Projects**

### Expected Result
- Multiple projects updated simultaneously
- Time saved on repetitive operations
- Consistent updates across projects

---

## Use Case 1.9: Configure Project Code Rules

### Scenario
An administrator wants to customize how project codes are generated to match organizational standards.

### Steps

#### Step 1: Navigate to Code Rules
1. Go to **TPO Management > Project Code Rules**
2. View existing rules or create new one

#### Step 2: Create Code Rule
1. Click **Create** button
2. Fill in:
   - **Rule Name**: e.g., "Standard Format"
   - **Code Format**: Enter format with placeholders
     - Example: `{YEAR}-{CLIENT_CODE}-{SEQUENCE}`
     - Available: {YEAR}, {CLIENT_CODE}, {TYPE}, {SEQUENCE}
   - **Sequence**: Set priority (lower numbers = higher priority)

#### Step 3: Configure Format Options
1. **Format Options** tab:
   - ✓ **Include Year**: Add year to code
     - **Year Format**: YYYY (2025) or YY (25)
   - ✓ **Include Client Code**: Use client reference/initials
     - **Client Code Field**: Field to use (default: 'ref')
   - ✓ **Include Project Type**: Add project type
     - **Project Type Field**: Field name on project

#### Step 4: Configure Sequence
1. **Sequence Configuration** tab:
   - **Sequence Prefix**: Optional prefix for sequence part
   - **Sequence Padding**: Number of digits (e.g., 4 = 0001)
   - **Sequence Start**: Starting number (default: 1)

#### Step 5: Preview and Save
1. Check **Preview** field to see example code
2. Set **Active** to enable the rule
3. Click **Save**

### Expected Result
- Custom project code format configured
- New projects use the configured format
- Preview shows how codes will look

---

## Use Case 1.10: View Project Dashboard

### Scenario
A project manager wants a quick overview of project health and status.

### Steps

#### Step 1: Access Dashboard
1. Navigate to **TPO Management > Project Dashboard**
2. Or open a project and switch to dashboard view

#### Step 2: View Project Overview
1. **Overview** tab shows:
   - **Project Health**:
     - Phase completion percentage (progress bar)
     - Overdue status indicator
     - Days remaining until end date
   - **Document Summary**:
     - Total documents count
     - Counts by document type (BOQs, Shop Drawings, RFIs, etc.)

#### Step 3: View Team Information
1. **Team** tab shows all assigned team members

#### Step 4: View Relationships
1. **Relationships** tab shows:
   - Parent project (if part of hierarchy)
   - Child projects
   - Related projects

### Expected Result
- Quick visual overview of project status
- Easy identification of issues (overdue, missing documents)
- Better project management decisions

---

## Use Case 1.11: Manage Project Relationships

### Scenario
A project manager needs to link related projects or create a project hierarchy.

### Steps

#### Step 1: Open Project
1. Navigate to **TPO Management > Projects**
2. Open the project you want to configure

#### Step 2: Set Parent Project
1. Go to **Project Relationships** tab
2. **Hierarchy** section:
   - **Parent Project**: Select a parent project if this is a sub-project
   - **Child Projects**: (Read-only) Shows projects that have this as parent

#### Step 3: Link Related Projects
1. **Related Projects** section:
   - **Related Projects**: Select projects that are related to this one
   - Use tags to add/remove related projects
   - **Related Projects Count**: Shows number of linked projects

### Expected Result
- Project hierarchy established
- Related projects linked for easy navigation
- Better organization of complex project structures

---

## Best Practices

### Project Creation
- **Use templates** for similar projects to save time and ensure consistency
- **Complete all fields** during creation to avoid missing information later
- **Assign all team members** upfront to enable proper workflow
- **Set realistic dates** based on project scope
- **Use descriptive project names** for easy identification
- **Configure code rules** to match organizational standards

### Project Management
- **Update phase regularly** as project progresses
- **Review dashboard** daily for project health indicators
- **Use bulk operations** for managing multiple projects
- **Use filters** to manage multiple projects efficiently
- **Archive completed projects** to keep active list clean
- **Link related projects** to maintain project relationships

### Document Control
- **Establish clear naming conventions** using Document Control Code
- **Train team members** on naming standards
- **Review document counts** weekly for project health
- **Use templates** to standardize project setup

---

## Related Use Cases

- [BOQ Management](../02_pre_execution_planning/boq.md)
- [Shop Drawing Management](../03_execution_monitoring/shop_drawing.md)
- [RFI Management](../03_execution_monitoring/rfi.md)

---

## Troubleshooting

### Issue: Cannot see Projects menu
**Solution**: Check user permissions - ensure you have TPO Manager or Project Manager role

### Issue: Cannot assign team members
**Solution**: Verify users exist in Odoo and have appropriate access rights

### Issue: Project code not auto-generating
**Solution**: 
- Check if a Project Code Rule is active in **TPO Management > Project Code Rules**
- If no rule exists, system will use default sequence
- Verify sequence configuration in the active code rule

### Issue: Template not appearing in dropdown
**Solution**: 
- Ensure template is marked as Active
- Check user permissions for template access
- Verify template exists in **TPO Management > Project Templates**

### Issue: Cannot duplicate project
**Solution**: 
- Ensure you have write permissions on projects
- Verify the source project is not archived
- Check that project model is properly configured

### Issue: Client not appearing in dropdown
**Solution**: Create client first via Contacts app, then return to project creation

---

**Last Updated**: November 2025

**Note**: This document has been updated to include new features:
- Project Templates (Use Case 1.6)
- Project Cloning (Use Case 1.7)
- Bulk Operations (Use Case 1.8)
- Project Code Rules (Use Case 1.9)
- Project Dashboard (Use Case 1.10)
- Project Relationships (Use Case 1.11)

