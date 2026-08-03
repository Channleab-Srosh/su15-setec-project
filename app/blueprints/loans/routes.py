from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.models import Borrower, Loan, RepaymentSchedule
from datetime import datetime, timedelta
from . import loans_bp
from flask import send_file
from io import BytesIO
from datetime import datetime
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

# @loans_bp.route('/download/<int:id>/pdf')
# @login_required
# def download_pdf(id):
#     """Download repayment schedule as PDF"""
#     loan = Loan.query.get_or_404(id)
#     schedules = RepaymentSchedule.query.filter_by(loan_id=id).order_by(RepaymentSchedule.installment_no).all()
#
#     if not schedules:
#         flash('No repayment schedule found for this loan.', 'warning')
#         return redirect(url_for('loans.detail', id=id))
#
#     # Create PDF
#     buffer = BytesIO()
#     doc = SimpleDocTemplate(
#         buffer,
#         pagesize=landscape(A4),
#         leftMargin=40,
#         rightMargin=40,
#         topMargin=40,
#         bottomMargin=40
#     )
#     elements = []
#
#     styles = getSampleStyleSheet()
#     title_style = ParagraphStyle(
#         'TitleStyle',
#         parent=styles['Title'],
#         fontSize=16,
#         alignment=1,  # Center
#         spaceAfter=20,
#         fontName='Helvetica-Bold'
#     )
#     normal_style = ParagraphStyle(
#         'NormalStyle',
#         parent=styles['Normal'],
#         fontSize=9
#     )
#     heading_style = ParagraphStyle(
#         'HeadingStyle',
#         parent=styles['Normal'],
#         fontSize=10,
#         fontName='Helvetica-Bold'
#     )
#
#     # ===== TITLE =====
#     elements.append(Paragraph("LOAN REPAYMENT SCHEDULE", title_style))
#     elements.append(Spacer(1, 10))
#
#     # ===== HEADER INFO =====
#     info = [
#         f"<b>Loan ID:</b> {loan.loan_id}",
#         f"<b>Borrower:</b> {loan.borrower.full_name}",
#         f"<b>Amount:</b> ${float(loan.loan_amount):,.2f}",
#         f"<b>Interest Rate:</b> {loan.interest_rate}%",
#         f"<b>Duration:</b> {loan.duration_month} months",
#         f"<b>Application Date:</b> {loan.application_date}",
#         f"<b>Approval Date:</b> {loan.approval_date or 'N/A'}",
#         f"<b>Status:</b> {loan.status}",
#         f"<b>Generated On:</b> {datetime.now().strftime('%Y-%m-%d %H:%M')}"
#     ]
#     info_text = " &nbsp;&nbsp;|&nbsp;&nbsp; ".join(info)
#     elements.append(Paragraph(info_text, normal_style))
#     elements.append(Spacer(1, 15))
#
#     # ===== TABLE =====
#     headers = ['#', 'Due Date', 'Principal ($)', 'Interest ($)', 'Total ($)', 'Balance ($)', 'Status']
#     col_widths = [0.5*inch, 0.9*inch, 0.8*inch, 0.8*inch, 0.8*inch, 0.8*inch, 0.9*inch]
#
#     table_data = [headers]
#     for s in schedules:
#         status_display = s.status
#         if s.status == 'PAID':
#             status_display = '✅ PAID'
#         elif s.status == 'OVERDUE':
#             status_display = '⚠️ OVERDUE'
#         elif s.status == 'PENDING':
#             status_display = '⏳ PENDING'
#         row = [
#             str(s.installment_no),
#             str(s.due_date),
#             f"${float(s.principal):,.2f}" if s.principal else "$0.00",
#             f"${float(s.interest):,.2f}" if s.interest else "$0.00",
#             f"${float(s.total_payment):,.2f}" if s.total_payment else "$0.00",
#             f"${float(s.balance):,.2f}" if s.balance else "$0.00",
#             status_display
#         ]
#         table_data.append(row)
#
#     table = Table(table_data, colWidths=col_widths, repeatRows=1)
#     table.setStyle(TableStyle([
#         ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2C3E50')),
#         ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
#         ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
#         ('FONTSIZE', (0, 0), (-1, 0), 10),
#         ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
#         ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
#         ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
#         ('FONTSIZE', (0, 1), (-1, -1), 8),
#         ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
#         ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#F8F9FA'), colors.HexColor('#E9ECEF')]),
#     ]))
#     elements.append(table)
#     elements.append(Spacer(1, 15))
#
#     # ===== SUMMARY =====
#     total_principal = sum(float(s.principal) or 0 for s in schedules)
#     total_interest = sum(float(s.interest) or 0 for s in schedules)
#     total_payment = sum(float(s.total_payment) or 0 for s in schedules)
#     pending_count = sum(1 for s in schedules if s.status == 'PENDING')
#     paid_count = sum(1 for s in schedules if s.status == 'PAID')
#     overdue_count = sum(1 for s in schedules if s.status == 'OVERDUE')
#
#     summary = f"""
#     <b>SUMMARY</b><br/>
#     Total Principal: ${total_principal:,.2f} &nbsp;|&nbsp;
#     Total Interest: ${total_interest:,.2f} &nbsp;|&nbsp;
#     Total Payment: ${total_payment:,.2f}<br/>
#     Total Installments: {len(schedules)} &nbsp;|&nbsp;
#     PENDING: {pending_count} &nbsp;|&nbsp;
#     PAID: {paid_count} &nbsp;|&nbsp;
#     OVERDUE: {overdue_count}
#     """
#     elements.append(Paragraph(summary, normal_style))
#
#     # Build PDF
#     doc.build(elements)
#     buffer.seek(0)
#
#     filename = f"repayment_schedule_loan_{loan.loan_id}_{datetime.now().strftime('%Y%m%d')}.pdf"
#     return send_file(
#         buffer,
#         download_name=filename,
#         as_attachment=True,
#         mimetype='application/pdf'
#     )




@loans_bp.route('/')
@login_required
def index():
    loans = Loan.query.all()
    return render_template('loans/index.html', loans=loans)


@loans_bp.route('/detail/<int:id>')
@login_required
def detail(id):
    loan = Loan.query.get_or_404(id)
    schedules = RepaymentSchedule.query.filter_by(loan_id=id).order_by(RepaymentSchedule.installment_no).all()
    return render_template('loans/detail.html', loan=loan, schedules=schedules)


@loans_bp.route('/apply', methods=['GET', 'POST'])
@login_required
def apply():
    borrowers = Borrower.query.filter_by(status='ACTIVE').all()
    if request.method == 'POST':
        loan = Loan(
            borrower_id=request.form['borrower_id'],
            loan_amount=request.form['loan_amount'],
            interest_rate=request.form['interest_rate'],
            duration_month=int(request.form['duration_month']),
            application_date=datetime.now().date(),
            status='PENDING'
        )
        db.session.add(loan)
        db.session.commit()
        flash('Loan application submitted.', 'success')
        return redirect(url_for('loans.index'))
    return render_template('loans/apply.html', borrowers=borrowers)


@loans_bp.route('/approve/<int:id>', methods=['POST'])
@login_required
def approve(id):
    if not current_user.is_admin:
        flash('Only admin can approve.', 'danger')
        return redirect(url_for('loans.index'))
    loan = Loan.query.get_or_404(id)
    if loan.status != 'PENDING':
        flash('Loan already processed.', 'warning')
        return redirect(url_for('loans.index'))
    loan.status = 'APPROVED'
    loan.approved_by = current_user.user_id
    loan.approval_date = datetime.now().date()
    db.session.commit()
    generate_schedule(loan)
    flash('Loan approved and schedule generated.', 'success')
    return redirect(url_for('loans.index'))


@loans_bp.route('/reject/<int:id>', methods=['POST'])
@login_required
def reject(id):
    if not current_user.is_admin:
        flash('Only admin can reject.', 'danger')
        return redirect(url_for('loans.index'))
    loan = Loan.query.get_or_404(id)
    if loan.status != 'PENDING':
        flash('Loan already processed.', 'warning')
        return redirect(url_for('loans.index'))

    reason = request.form.get('rejection_reason', 'No reason provided.')
    loan.status = 'REJECTED'
    loan.rejection_reason = reason
    db.session.commit()
    flash(f'Loan rejected. Reason: {reason}', 'warning')
    return redirect(url_for('loans.index'))


def generate_schedule(loan):
    principal = float(loan.loan_amount)
    annual_rate = float(loan.interest_rate) / 100
    monthly_rate = annual_rate / 12
    n = loan.duration_month
    if monthly_rate == 0:
        monthly_payment = principal / n
    else:
        monthly_payment = principal * monthly_rate * ((1 + monthly_rate) ** n) / (((1 + monthly_rate) ** n) - 1)
    monthly_payment = round(monthly_payment, 2)
    balance = principal
    due = loan.approval_date or datetime.now().date()
    for i in range(1, n + 1):
        interest_part = balance * monthly_rate
        principal_part = monthly_payment - interest_part
        if i == n:
            principal_part = balance
            monthly_payment = balance + interest_part
        balance -= principal_part
        schedule = RepaymentSchedule(
            loan_id=loan.loan_id,
            installment_no=i,
            due_date=due + timedelta(days=30 * i),
            principal=round(principal_part, 2),
            interest=round(interest_part, 2),
            total_payment=round(monthly_payment, 2),
            balance=round(balance, 2),
            status='PENDING'
        )
        db.session.add(schedule)
    db.session.commit()

# ============================================
# STAFF PDF (with Status, full details)
# ============================================
@loans_bp.route('/download/<int:id>/pdf')
@login_required
def download_pdf(id):
    loan = Loan.query.get_or_404(id)
    schedules = RepaymentSchedule.query.filter_by(loan_id=id).order_by(RepaymentSchedule.installment_no).all()
    if not schedules:
        flash('No repayment schedule found for this loan.', 'warning')
        return redirect(url_for('loans.detail', id=id))

    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=landscape(A4), leftMargin=40, rightMargin=40, topMargin=40, bottomMargin=40)
    elements = []
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle('TitleStyle', parent=styles['Title'], fontSize=18, alignment=1, spaceAfter=20, fontName='Helvetica-Bold')
    header_style = ParagraphStyle('HeaderStyle', parent=styles['Normal'], fontSize=10, fontName='Helvetica', leading=14)
    normal_style = ParagraphStyle('NormalStyle', parent=styles['Normal'], fontSize=9)

    elements.append(Paragraph("LOAN REPAYMENT SCHEDULE", title_style))
    elements.append(Spacer(1, 10))

    # Header (with Status)
    header_lines = [
        f"<b>Loan ID:</b> {loan.loan_id}",
        f"<b>Borrower:</b> {loan.borrower.full_name}",
        f"<b>Amount:</b> ${float(loan.loan_amount):,.2f}",
        f"<b>Interest Rate:</b> {loan.interest_rate}%",
        f"<b>Duration:</b> {loan.duration_month} months",
        f"<b>Application Date:</b> {loan.application_date}",
        f"<b>Approval Date:</b> {loan.approval_date or 'N/A'}",
        f"<b>Status:</b> {loan.status}",
        f"<b>Generated On:</b> {datetime.now().strftime('%Y-%m-%d %H:%M')}"
    ]
    for line in header_lines:
        elements.append(Paragraph(line, header_style))
    elements.append(Spacer(1, 15))

    # Table
    headers = ['No', 'Due Date', 'Principal ($)', 'Interest ($)', 'Total ($)', 'Balance ($)', 'Status']
    col_widths = [0.5*inch, 0.9*inch, 0.8*inch, 0.8*inch, 0.8*inch, 0.8*inch, 0.9*inch]
    table_data = [headers]
    for s in schedules:
        status_display = s.status
        if s.status == 'PAID':
            status_display = 'PAID ✅'
        elif s.status == 'OVERDUE':
            status_display = 'OVERDUE ⚠️'
        elif s.status == 'PENDING':
            status_display = 'PENDING ⏳'
        row = [
            str(s.installment_no),
            str(s.due_date),
            f"${float(s.principal):,.2f}" if s.principal else "$0.00",
            f"${float(s.interest):,.2f}" if s.interest else "$0.00",
            f"${float(s.total_payment):,.2f}" if s.total_payment else "$0.00",
            f"${float(s.balance):,.2f}" if s.balance else "$0.00",
            status_display
        ]
        table_data.append(row)

    table = Table(table_data, colWidths=col_widths, repeatRows=1)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2C3E50')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#F8F9FA'), colors.HexColor('#E9ECEF')]),
    ]))
    elements.append(table)
    elements.append(Spacer(1, 15))

    # Summary
    total_principal = sum(float(s.principal) or 0 for s in schedules)
    total_interest = sum(float(s.interest) or 0 for s in schedules)
    total_payment = sum(float(s.total_payment) or 0 for s in schedules)
    pending_count = sum(1 for s in schedules if s.status == 'PENDING')
    paid_count = sum(1 for s in schedules if s.status == 'PAID')
    overdue_count = sum(1 for s in schedules if s.status == 'OVERDUE')

    summary = f"""
    <b>SUMMARY</b><br/><br/>
    Total Principal: ${total_principal:,.2f} &nbsp;&nbsp;|&nbsp;&nbsp;
    Total Interest: ${total_interest:,.2f} &nbsp;&nbsp;|&nbsp;&nbsp;
    Total Payment: ${total_payment:,.2f}<br/><br/>
    Total Installments: {len(schedules)} &nbsp;&nbsp;|&nbsp;&nbsp;
    PENDING: {pending_count} &nbsp;&nbsp;|&nbsp;&nbsp;
    PAID: {paid_count} &nbsp;&nbsp;|&nbsp;&nbsp;
    OVERDUE: {overdue_count}
    """
    elements.append(Paragraph(summary, normal_style))

    # Footer
    elements.append(Spacer(1, 20))
    footer_style = ParagraphStyle('FooterStyle', parent=styles['Normal'], fontSize=8, alignment=1, textColor=colors.grey)
    elements.append(Paragraph("This is a system-generated document for internal use.", footer_style))

    doc.build(elements)
    buffer.seek(0)
    filename = f"repayment_schedule_loan_{loan.loan_id}_{datetime.now().strftime('%Y%m%d')}.pdf"
    return send_file(buffer, download_name=filename, as_attachment=True, mimetype='application/pdf')



@loans_bp.route('/download/<int:id>/customer-pdf')
@login_required
def download_customer_pdf(id):
    """Download repayment schedule for customer (clean, no status)"""
    loan = Loan.query.get_or_404(id)
    schedules = RepaymentSchedule.query.filter_by(loan_id=id).order_by(RepaymentSchedule.installment_no).all()

    if not schedules:
        flash('No repayment schedule found for this loan.', 'warning')
        return redirect(url_for('loans.detail', id=id))

    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=landscape(A4),
        leftMargin=40,
        rightMargin=40,
        topMargin=40,
        bottomMargin=40
    )
    elements = []

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'TitleStyle',
        parent=styles['Title'],
        fontSize=18,
        alignment=1,
        spaceAfter=20,
        fontName='Helvetica-Bold'
    )
    header_style = ParagraphStyle(
        'HeaderStyle',
        parent=styles['Normal'],
        fontSize=10,
        fontName='Helvetica',
        leading=14
    )
    normal_style = ParagraphStyle(
        'NormalStyle',
        parent=styles['Normal'],
        fontSize=9
    )

    # ===== TITLE =====
    elements.append(Paragraph("LOAN REPAYMENT SCHEDULE", title_style))
    elements.append(Spacer(1, 10))

    # ===== HEADER INFO (Customer - No Status, No Internal Notes) =====
    header_lines = [
        f"<b>Loan ID:</b> {loan.loan_id}",
        f"<b>Borrower:</b> {loan.borrower.full_name}",
        f"<b>Amount:</b> ${float(loan.loan_amount):,.2f}",
        f"<b>Interest Rate:</b> {loan.interest_rate}%",
        f"<b>Duration:</b> {loan.duration_month} months",
        f"<b>Application Date:</b> {loan.application_date}",
        f"<b>Approval Date:</b> {loan.approval_date or 'N/A'}",
        f"<b>Generated On:</b> {datetime.now().strftime('%Y-%m-%d %H:%M')}"
    ]

    for line in header_lines:
        elements.append(Paragraph(line, header_style))
    elements.append(Spacer(1, 15))

    # ===== TABLE (Without Status Column) =====
    headers = ['No', 'Due Date', 'Principal ($)', 'Interest ($)', 'Total ($)', 'Balance ($)']
    col_widths = [0.5 * inch, 0.9 * inch, 0.8 * inch, 0.8 * inch, 0.8 * inch, 0.8 * inch]

    table_data = [headers]
    for s in schedules:
        row = [
            str(s.installment_no),
            str(s.due_date),
            f"${float(s.principal):,.2f}" if s.principal else "$0.00",
            f"${float(s.interest):,.2f}" if s.interest else "$0.00",
            f"${float(s.total_payment):,.2f}" if s.total_payment else "$0.00",
            f"${float(s.balance):,.2f}" if s.balance else "$0.00"
        ]
        table_data.append(row)

    table = Table(table_data, colWidths=col_widths, repeatRows=1)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2C3E50')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#F8F9FA'), colors.HexColor('#E9ECEF')]),
    ]))
    elements.append(table)
    elements.append(Spacer(1, 15))

    # ===== SUMMARY =====
    total_principal = sum(float(s.principal) or 0 for s in schedules)
    total_interest = sum(float(s.interest) or 0 for s in schedules)
    total_payment = sum(float(s.total_payment) or 0 for s in schedules)

    summary = f"""
    <b>SUMMARY</b><br/><br/>
    Total Principal: ${total_principal:,.2f} &nbsp;&nbsp;|&nbsp;&nbsp;
    Total Interest: ${total_interest:,.2f} &nbsp;&nbsp;|&nbsp;&nbsp;
    Total Payment: ${total_payment:,.2f}<br/><br/>
    Total Installments: {len(schedules)}
    """
    elements.append(Paragraph(summary, normal_style))

    # Build PDF
    doc.build(elements)
    buffer.seek(0)

    filename = f"repayment_schedule_customer_{loan.loan_id}_{datetime.now().strftime('%Y%m%d')}.pdf"
    return send_file(
        buffer,
        download_name=filename,
        as_attachment=True,
        mimetype='application/pdf'
    )