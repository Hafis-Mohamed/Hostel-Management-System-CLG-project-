from django.urls import path
from . import views
from .views import *

urlpatterns = [
    path('', index,name='index'),
    path('studentregister/', views.studentreg,name='studentregister'),
    path('studentlogin/',views.studentlog,name='studentlogin'),
    path('adminlogin/',views.adminlog,name='adminlogin'),
    path('parentregister/<str:email>/',views.parentreg,name='parentregister'),
    path('parentlogin/',views.parentlog,name='parentlogin'),
    path('matronlogin/',views.matronlog,name='matronlogin'),
    path('matrondash/',views.matrondash,name='matrondash'),
    path('studentlistmatron/',views.liststudentsmatron,name='studentlistmatron'),
    path('matron_view_details/<sid>/',views.matron_view_details,name='matron_view_details'),
    path('parentlistmatron/',views.listparentsmatron,name='parentlistmatron'),
    path('parent_dash/',views.parentdash,name='parentdash'),
    path('admindash/',views.admindash,name='admindash'),
    path('studentlist/',views.liststudents,name='studentlist'),
    path('view_details/<sid>/',views.view_details,name='view_details'),
    path('delstudent/<sid>/',views.delstudent,name='delstudent'),
    path('ediprofile/<sid>/',views.editstudent,name='editstudent'),
    path('editparent/<pid>/',views.editparent,name='editparent'),
    path('about/',views.about,name='about'),
    path('userlogout/',views.logout,name='userlogout'),
    path('parentlist/',views.listparents,name='parentlist'),
    path('studentdash/',views.studentdash,name='studentdash'),
    path('studentprofile/',views.studentprofile,name='studentprofile'),
    path('parentprofile/',views.parentprofile,name='parentprofile'),
    
    path('mess/',views.mess,name='mess'),
    path('mess_list/',views.mess_list,name='mess_list'),
    path('messlist_view/',views.messlist_view,name='messlist_view'),
    path('mess_list_admin/',views.mess_list_admin,name='mess_list_admin'),
    path('mess_edit/<int:id>/', views.mess_edit, name='mess_edit'),
    
    path('submit_feedback/', views.submit_feedback, name='submit_feedback'),
    path('view_feedback/', views.view_feedback, name='view_feedback'),
    path('viewfeedback_matron/', views.viewfeedback_matron, name='viewfeedback_matron'),
    path('parent_feedback/',views.parent_feedback,name='parent_feedback'),

    path('send_leave_application/',views.send_leave_application,name='send_leave_application'),
    path('application_status/',views.application_status,name='application_status'),
    path('view_leave_application/',views.view_leave_application,name='view_leave_application'),
    path('update_leave_status/',views.update_leave_status,name='update_leave_status'),

    path('view_matron/', views.view_matron, name='view_matron'),
    path('view_matron_details/', views.view_matron_details, name='view_matron_details'),
        
    path('add-room/', views.add_room, name='add_room'),
    path('view-rooms/', views.view_rooms, name='view_rooms'),
    path('allocate-students/<int:room_id>/', views.allocate_students, name='allocate_students'),
    path('allocated_rooms/',views.allocated_rooms,name='allocated_rooms'),
    path('deallocate_student/<int:room_id>/<int:student_id>/', views.deallocate_student, name='deallocate_student'),
    path('visitor/',views.visitor,name='visitor'),
    path('requests/',views.requests,name='requests'),
    path('view_request/',views.view_request,name='view_request'),
    path('visitor_requests/', visitor_requests, name='visitor_requests'),
    path('view_visitors/',views.view_visitors,name='view_visitors'),
    path('update-visitor-status/<int:visitor_id>/', views.update_visitor_status, name='update_visitor_status'),
    path('view_allocated_room/', views.view_allocated_room, name='view_allocated_room'),
    path('admin_view_rooms/', views.admin_view_rooms, name='admin_view_rooms'),

    path('initiate_payment/', views.initiate_payment, name='initiate_payment'),
    path('confirm_payment/', views.confirm_payment, name='confirm_payment'),
    path('payment_details/', payment_details, name='payment_details'),
    path('payment_dtls/', payement_dtls, name='payment_dtls'),

    path('notices/',views.notices,name='notices'),
    path('mnotices/',views.mnotices,name='mnotices'),
    path('notifications/',views.notifications,name='notifications'),
    path('nlist/',views.nlist,name='nlist'),
    path('view_latest_noti/',views.view_latest_noti,name='view_latest_noti'),
    path('all_notifications/',views.all_notifications,name='all_notifications'),
    path('pnotifications/',views.pnotifications,name='pnotifications'),
    path('pnlist/',views.pnlist,name='pnlist'),
    path('view_latest_pnoti/',views.view_latest_pnoti,name='view_latest_pnoti'),
    path('all_pnotifications/',views.all_pnotifications,name='all_pnotifications'),
    path('mnotifications/',views.mnotifications,name='mnotifications'),
    path('mnlist/',views.mnlist,name='mnlist'),
    path('mpnotifications/',views.mpnotifications,name='mpnotifications'),
    path('mpnlist/',views.mpnlist,name='mpnlist'),
    
    path('feestructure/',views.feestructure,name='feestructure'),
    path('mess_menu/',views.mess_menu,name='mess_menu'),
    path('rulesregulations/',views.rulesregulations,name='rulesregulations'),

    path('attendance/', views.room_list_for_attendance, name='room_list_for_attendance'),
    path('rooms/<int:room_id>/take-attendance/', views.take_attendance, name='take_attendance'),
    path('rooms/<int:room_id>/attendance-history/', views.view_attendance_history, name='view_attendance_history'),
    path('attendance/<int:attendance_id>/detail/', views.attendance_detail, name='attendance_detail'),
    path('admin_attendance/', views.admin_room_list_for_attendance, name='admin_room_list_for_attendance'),
    path('rooms/<int:room_id>/admin-attendance-history/', views.admin_view_attendance_history, name='admin_view_attendance_history'),
    path('admin-attendance/<int:attendance_id>/detail/', views.admin_attendance_detail, name='admin_attendance_detail'),
    path('rooms/<int:room_id>/parent-attendance-history/', views.parent_view_attendance_history, name='parent_view_attendance_history'),
    path('parent-attendance/<int:attendance_id>/detail/', views.parent_attendance_detail, name='parent_attendance_detail'),
   

    path('matron_list/', views.matron_list, name='matron_list'),
    path('matrons/add/', views.add_matron, name='add_matron'),
    path('matrons/<int:pk>/delete/', views.delete_matron, name='delete_matron'), 
    path('viewmatron/', views.viewmatron, name='viewmatron'), 

    path('leave_request_list/', leave_request_list, name='leave_request_list'),
    path('leave_request_detail/<int:pk>/', leave_request_detail, name='leave_request_detail'),
]



