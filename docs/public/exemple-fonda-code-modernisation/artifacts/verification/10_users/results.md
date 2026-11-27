# Résultats des tests de 10_users

Rejoués en entier le 2026-11-24 après correction de l'analyse, sur http://localhost:8080 (Docker local, environnement de test), rôles visiteur, `ACT-member`, `ACT-admin`. `<unique>` = `u135755` ; `<uid>` = 26, `<wid>` = 27, `<adid>` = 20, `<aemail>` vide (codes non recopiés). Le bannissement de T123 a été levé par T133 (table `user_ban` vide après le passage). Les scénarios d'écran et l'essai IP viennent du premier passage.

| Test | Point | Verdict | Preuve |
|---|---|---|---|
| T01 | Écrans · inscription-defaut (R1) | prouvé | 200 ; trouvé « Registration » trouvé « name="register" » trouvé « type='checkbox' checked="checked" » |
| T02 | RA-01_user_registration-05 | prouvé | 200 ; trouvé « Please enter your email. » trouvé « Please enter your username. » trouvé « Please enter your password. » trouvé « You should agree with the Terms and Conditions. » |
| T03 | RA-01_user_registration-06 | prouvé | 200 ; trouvé « Incorrect email format. » absent « Your registration has been successful! » |
| T04 | RA-01_user_registration-07 (D16) | prouvé | 200 ; trouvé « Incorrect email format. » |
| T05 | RA-01_user_registration-08 | prouvé | 200 ; trouvé « The password must be 3-10 character. » |
| T06 | RA-01_user_registration-08 | prouvé | 200 ; trouvé « The password must be 3-10 character. » |
| T07 | Effet de bord · user (RA-01_user_registration-01) | prouvé | `0` |
| T07@après-T08 | Effet de bord · user (RA-01_user_registration-01) | prouvé | `1` |
| T08 | RA-01_user_registration-01, RA-01_user_registration-02 (D7) | prouvé | 200 ; trouvé « Your registration has been successful! » trouvé « user-registration.php?id= » trouvé « password:  » |
| T09 | R6 (RA-01_user_registration-01) | prouvé | `0/32` |
| T10 | RA-01_user_registration-03 | prouvé | `Ku135755kkkkkkkkkk` |
| T11 | RA-01_user_registration-04 (D14) | prouvé | `10` |
| T12 | Effet de bord · user (préalable) | prouvé | `26` |
| T13 | Effet de bord · user (préalable, D14) | prouvé | `ku135755kk` |
| T14 | Effet de bord · user (préalable) | prouvé | `daedaf2909abc33b9b90bf43ae7b98fa` |
| T15 | RA-08_user_new_password-05 (préalable) | prouvé | `dernier` |
| T16 | RA-08_user_new_password-05 (D11) | prouvé | 200 ; trouvé « Your password has been succesfuly changed! » trouvé « 302 » |
| T17 | Effet de bord · user (D11) | prouvé | `0` |
| T18 | RA-01_user_registration-09 | prouvé | 200 ; trouvé « This email has already registered in our system. » |
| T19 | RA-01_user_registration-10 | prouvé | 200 ; trouvé « This username has already registered in our system. » |
| T20 | Effet de bord · user (RA-01_user_registration-10) | prouvé | `0` |
| T21 | RA-01_user_registration-12 (D11) | prouvé | `302` |
| T22 | Effet de bord · user (RA-01_user_registration-12) | prouvé | `1` |
| T23 | Effet de bord · user (préalable) | prouvé | `27` |
| T24 | RA-09_user_public_view-02 | prouvé | 200 ; trouvé « The requested user is inactive or not exist. » |
| T25 | RA-09_user_public_view-01 | prouvé | 200 ; trouvé « Profile page of » trouvé « Member since » trouvé « Review this user » trouvé « User's ads » |
| T26 | RA-09_user_public_view-02 | prouvé | 200 ; trouvé « The requested user is inactive or not exist. » absent « Profile page of » |
| T27 | RA-09_user_public_view-03 (D12) | prouvé | 200 ; trouvé « Profile page of » trouvé « wu135755@example.com » absent « inactive or not exist » |
| T28 | RA-03_user_login-04, R11 | prouvé | `302 http://localhost:8080/index.php` |
| T29 | RA-03_user_login-04 | prouvé | 200 ; trouvé « Please enter your username or email. » trouvé « Please enter your password. » |
| T30 | RA-03_user_login-05 | prouvé | `302` |
| T31 | RA-03_user_login-05 | prouvé | 200 ; trouvé « Incorrect username/email or password. » absent « Please enter your password. » |
| T32 | RA-03_user_login-07 (D25) | prouvé | 200 ; trouvé « Incorrect username/email or password. » |
| T33 | RA-03_user_login-06 (D10) | prouvé | `302` |
| T34 | RA-03_user_login-06 (D10) | prouvé | 200 ; trouvé « Incorrect username/email or password. » trouvé « form_user_login » |
| T35 | RA-03_user_login-01, R11 | prouvé | `302 http://localhost:8080/category-list.php` |
| T36 | RA-03_user_login-03 (D9), RA-03_user_login-01 | prouvé | 200 ; trouvé « User profile » trouvé « xu135755@example.com » trouvé « Welcome » trouvé « New password » trouvé « Logout » trouvé « 200 » |
| T37 | Effet de bord · user (D9) | prouvé | `0` |
| T38 | R27 (préalable : annonce déposée connecté) | prouvé | 200 ; trouvé « Your ad has been placed successfuly! » trouvé « See Ad » |
| T39 | R27 (préalable) | prouvé | 200 ; trouvé « Your ad has been placed successfuly! » |
| T40 | Effet de bord · ad (préalable à D2) | prouvé | `2` |
| T41 | RA-02_account_activation-02 | prouvé | 200 ; trouvé « Incorrect activation data! » |
| T42 | RA-02_account_activation-01 | prouvé | 200 ; trouvé « Your account has been succesfuly activated! » |
| T43 | Effet de bord · user (RA-02_account_activation-01) | prouvé | `1` |
| T44 | RA-02_account_activation-03 (D24) | prouvé | 200 ; trouvé « Your account has been succesfuly activated! » |
| T45 | RA-02_account_activation-04 (préalable) | prouvé | `1` |
| T46 | RA-02_account_activation-04 (D24) | prouvé | 200 ; trouvé « Your account has been succesfuly activated! » |
| T47 | RA-09_user_public_view-01, RA-09_user_public_view-04 (D13) | prouvé | 200 ; trouvé « Profile page of » trouvé « ku135755kk » trouvé « description=xu135755@example.com » |
| T48 | RA-05_lost_password-03 | prouvé | 200 ; trouvé « Pleas enter your email » |
| T49 | RA-05_lost_password-04 | prouvé | 200 ; trouvé « Your email is formated incorrectly. » |
| T50 | RA-05_lost_password-05 (D30) | prouvé | 200 ; trouvé « Your email has not been registered in our system. » |
| T51 | RA-05_lost_password-01 | prouvé | 200 ; trouvé « Your password has been sent to your email address. » |
| T52 | RA-05_lost_password-06 | prouvé | `302` |
| T53 | Écrans · profil-defaut, RA-07_user_profile-05 | prouvé | 200 ; trouvé « User profile » trouvé « disabled='disabled' » trouvé « name="modify" » |
| T54 | RA-07_user_profile-02 | prouvé | 200 ; trouvé « Please enter your name. » |
| T55 | RA-07_user_profile-04 (D15) | prouvé | 200 ; trouvé « The format of webpage is incorrect. » |
| T56 | RA-07_user_profile-01 | prouvé | 200 ; trouvé « Your profile data has been succesfuly updated! » trouvé « value="Pmu135755" » |
| T57 | RA-07_user_profile-03 | prouvé | `http://example.com` |
| T58 | RA-07_user_profile-06 (R18) | prouvé | 200 ; trouvé « User profile » absent « succesfuly updated » absent « Please correct the following errors » |
| T59 | Effet de bord · user (RA-07_user_profile-06) | prouvé | `0` |
| T60 | RA-07_user_profile-07 (D11) | prouvé | 200 ; trouvé « Your profile data has been succesfuly updated! » trouvé « 302 » |
| T61 | Effet de bord · user (D11) | prouvé | `0` |
| T62 | Écrans · nouveau-mot-de-passe-defaut | prouvé | 200 ; trouvé « New password » trouvé « Current password » trouvé « name="change" » |
| T63 | RA-08_user_new_password-02 | prouvé | 200 ; trouvé « Please enter your current password. » trouvé « Please enter your new password. » |
| T64 | RA-08_user_new_password-03 | prouvé | 200 ; trouvé « Incorrect current password. » |
| T65 | RA-08_user_new_password-04 | prouvé | 200 ; trouvé « The new password has to be 3-10 character. » |
| T66 | RA-08_user_new_password-01 | prouvé | 200 ; trouvé « Your password has been succesfuly changed! » |
| T67 | Écrans · admin-connexion-defaut | prouvé | 200 ; trouvé « Lost password » trouvé « id="form_login" » |
| T68 | RA-04_admin_login-02 | prouvé | 200 ; trouvé « Please enter your username or email. » trouvé « Please enter your password. » |
| T69 | RA-04_admin_login-03 | prouvé | 200 ; trouvé « Incorrect username or password. » |
| T70 | RA-04_admin_login-01 | prouvé | 200 ; trouvé « Welcome: » trouvé « Logout » trouvé « User_ban » absent « id="form_login" » |
| T71 | RA-04_admin_login-04 (D29) | prouvé | 200 ; absent « Welcome: » absent « User_ban » absent « id="form_login" » |
| T72 | RA-06_admin_lost_password-05 | prouvé | `302` |
| T73 | Écrans · admin-rappel-mot-de-passe-defaut | prouvé | 200 ; trouvé « Lost Password » trouvé « name="user_lost_password" » |
| T74 | RA-06_admin_lost_password-03 | prouvé | 200 ; trouvé « Please enter your email » |
| T75 | RA-06_admin_lost_password-04 | prouvé | 200 ; trouvé « Your email is formated incorrectly. » |
| T76 | RA-06_admin_lost_password-01 (préalable, D22) | prouvé | `` |
| T77 | RA-06_admin_lost_password-02 | prouvé | 200 ; trouvé « Incorrect email. » |
| T78 | RA-06_admin_lost_password-01 | non testé | `<aemail>` vide (adresse de l'administrateur vide dans l'installation par défaut, D22) : cas prévu par l'attendu |
| T79 | RA-10_admin_user_list-02 | prouvé | `302 http://localhost:8080/admin/index.php` |
| T80 | RA-10_admin_user_list-02 | prouvé | `302` |
| T81 | RA-10_admin_user_list-01 | prouvé | 200 ; trouvé « Username » trouvé « Created » trouvé « Operations » trouvé « Delete » trouvé « user-edit.php?id= » absent « user-edit.php?id=1> » |
| T82 | RA-10_admin_user_list-03 (D21) | prouvé | `200` |
| T83 | Effet de bord · user (RA-10_admin_user_list-03) | prouvé | `0` |
| T84 | RA-10_admin_user_list-04 | prouvé | `200` |
| T85 | Effet de bord · user (RA-10_admin_user_list-04) | prouvé | `1` |
| T86 | RA-11_admin_user_create-03 | prouvé | `302` |
| T87 | RA-11_admin_user_create-03 | prouvé | `302` |
| T88 | Écrans · admin-compte-creation-defaut | prouvé | 200 ; trouvé « Create User » trouvé « name="user_create" » |
| T89 | RA-11_admin_user_create-02 | prouvé | 200 ; trouvé « Please enter your name. » trouvé « Please enter your username. » trouvé « Please enter your email. » trouvé « Please enter your password. » |
| T90 | RA-11_admin_user_create-01 (D1) | prouvé | 200 ; trouvé « This username has already registered in our system. » trouvé « This email has already registered in our system. » absent « created succesfuly » |
| T91 | Effet de bord · user (D1) | prouvé | `0` |
| T92 | RA-12_admin_user_edit-09 | prouvé | `302` |
| T93 | RA-12_admin_user_edit-09 | prouvé | `302` |
| T94 | RA-12_admin_user_edit-05 (D19) | prouvé | `302 http://localhost:8080/admin/index.php` |
| T95 | RA-12_admin_user_edit-05 (D19) | prouvé | `302` |
| T96 | RA-12_admin_user_edit-06 (D18) | prouvé | 200 ; absent « not exist. » trouvé « name="user_get" » |
| T97 | Écrans · admin-compte-edition-defaut (R24) | prouvé | 200 ; trouvé « Edit User » trouvé « ( id: 26 ) » trouvé « xu135755@example.com » trouvé « disabled='disabled' » |
| T98 | RA-12_admin_user_edit-03 | prouvé | 200 ; trouvé « Please enter your name. » |
| T99 | RA-12_admin_user_edit-04 (D15) | prouvé | 200 ; trouvé « The format of webpage is incorrect. » |
| T100 | RA-12_admin_user_edit-02 | prouvé | 200 ; trouvé « User modified succesfuly. » |
| T101 | Effet de bord · user (RA-12_admin_user_edit-02) | prouvé | `Eu135755/0` |
| T102 | RA-12_admin_user_edit-01 | prouvé | 200 ; trouvé « User modified succesfuly. » |
| T103 | Effet de bord · user (RA-12_admin_user_edit-01) | prouvé | `Eu135755/1` |
| T104 | RA-12_admin_user_edit-08 (D28) | prouvé | 200 ; trouvé « User modified succesfuly. » |
| T105 | RA-12_admin_user_edit-08 (D28) | prouvé | 200 ; trouvé « value='Eu135755' data-t='1' » |
| T106 | RA-13_admin_settings-08 | prouvé | `302` |
| T107 | RA-13_admin_settings-08 | prouvé | `302` |
| T108 | Écrans · admin-parametres-profil-defaut | prouvé | 200 ; trouvé « Setting Profile » trouvé « name="setting_profile" » |
| T109 | RA-13_admin_settings-02 | prouvé | 200 ; trouvé « Please enter your name. » trouvé « Please enter your username. » trouvé « Please enter your email. » |
| T110 | RA-13_admin_settings-03 | prouvé | 200 ; trouvé « This email has already registered in the system. » absent « Admin profile modified succesfuly. » |
| T111 | Écrans · admin-parametres-mot-de-passe-defaut | prouvé | 200 ; trouvé « Setting New password » trouvé « name="setting_password" » |
| T112 | RA-13_admin_settings-06 | prouvé | 200 ; trouvé « Please enter your current password. » trouvé « Please enter your new password. » |
| T113 | RA-13_admin_settings-07 | prouvé | 200 ; trouvé « Incorrect current password. » |
| T114 | RA-13_admin_settings-05 | prouvé | 200 ; trouvé « Your password changed succesfuly. » |
| T115 | RA-14_user_ban-07 (préalable) | prouvé | `20` |
| T116 | RA-14_user_ban-07 (R28) | prouvé | 200 ; trouvé « Ban user » trouvé « user-ban.php?id=26 » |
| T117 | RA-14_user_ban-07 (R28) | prouvé | 200 ; absent « Ban user » |
| T118 | RA-14_user_ban-04 | prouvé | `302` |
| T119 | RA-14_user_ban-04 | prouvé | `302` |
| T120 | Effet de bord · user (RA-14_user_ban-04) | prouvé | `1` |
| T121 | RA-14_user_ban-03 | prouvé | 200 ; trouvé « User not exists. » |
| T122 | Effet de bord · ad (RA-14_user_ban-02, D2) | prouvé | `2` |
| T122@après-T123 | Effet de bord · ad (RA-14_user_ban-02, D2) | prouvé | `1` |
| T123 | RA-14_user_ban-01 | prouvé | 200 ; trouvé « The user has been banned succesfuly. » |
| T124 | Effet de bord · user_ban (RA-14_user_ban-01) | prouvé | `xu135755@example.com/ku135755kk` |
| T125 | Effet de bord · user (RA-14_user_ban-01) | prouvé | `0` |
| T126 | RA-14_user_ban-05 (D5) | prouvé | 200 ; trouvé « User profile » trouvé « Welcome » trouvé « 200 » |
| T127 | RA-01_user_registration-13 (D32, R5) | prouvé | 200 ; trouvé « Your registration has been successful! » trouvé « user-registration.php?id= » |
| T128 | Effet de bord · user (RA-01_user_registration-13, D32) | prouvé | `1` |
| T141 | D32 | prouvé | `313932A9313638A93634A931` |
| T142 | RA-01_user_registration-11 (D6, R5) | prouvé | 200 ; trouvé « Your registration has been successful! » absent « user-registration.php?id= » |
| T143 | Effet de bord · user (RA-01_user_registration-11, D6) | prouvé | `0` |
| T129 | RA-15_admin_ban_list-01 | prouvé | 200 ; trouvé « xu135755@example.com » trouvé « Operations » trouvé « Delete » |
| T130 | RA-15_admin_ban_list-04 | prouvé | `302` |
| T131 | RA-15_admin_ban_list-03 | prouvé | 200 ; trouvé « You can ban user on the frontend. » |
| T132 | RA-15_admin_ban_list-03 | prouvé | 200 ; trouvé « You can ban user on the frontend. » |
| T133 | RA-15_admin_ban_list-02 (R29) | prouvé | 200 ; absent « xu135755@example.com » |
| T134 | Effet de bord · user_ban (RA-15_admin_ban_list-02) | prouvé | `0` |
| T135 | RA-15_admin_ban_list-02 | prouvé | 200 ; trouvé « Your registration has been successful! » trouvé « user-registration.php?id= » |
| T136 | Effet de bord · user (RA-15_admin_ban_list-02) | prouvé | `1` |
| T137 | RA-03_user_login-02 | prouvé | `302 http://localhost:8080/index.php` |
| T138 | RA-03_user_login-02 | prouvé | 200 ; trouvé « Registration » absent « Logout » trouvé « form_user_login » |
| T139 | RA-04_admin_login-05 | prouvé | `302` |
| T140 | RA-04_admin_login-05 | prouvé | `302` |
| T144 | D28 (inscription) | prouvé | 200 ; trouvé « Incorrect email format. » trouvé « value='q' data-recode='1' » |
| T145 | D28 (connexion de l'administration) | prouvé | 200 ; trouvé « Incorrect username or password. » trouvé « value='q' data-recode='1' » |
| T146 | D33 (connexion de l'administration) | prouvé | 200 ; trouvé « Incorrect username or password. » trouvé « value='clair9' » |
| T147 | D33 (inscription) | prouvé | 200 ; trouvé « Incorrect email format. » trouvé « value='clair9' » |
| admin-bannis-creation/defaut | R30 | prouvé | `captures/admin/admin-bannis-creation-defaut@1280.png` |
| admin-bannis-liste/vide | R29 | prouvé | `captures/admin/admin-bannis-liste-vide@1280.png` |
| admin-compte-creation/defaut | R23 | prouvé | `captures/admin/admin-compte-creation-defaut@1280.png` |
| admin-compte-creation/vide-soumis | R23 | prouvé | `captures/admin/admin-compte-creation-vide-soumis@1280.png` |
| admin-compte-creation/deja-enregistre | D1 | prouvé | `captures/admin/admin-compte-creation-deja-enregistre@1280.png` |
| admin-compte-edition/defaut | R24 | prouvé | `captures/admin/admin-compte-edition-defaut@1280.png` |
| admin-compte-edition/inexistant | D18 | prouvé | `captures/admin/admin-compte-edition-inexistant@1280.png` |
| admin-compte-edition/nom-vide | R24 | prouvé | `captures/admin/admin-compte-edition-nom-vide@1280.png` |
| admin-compte-edition/succes | R24 | prouvé | `captures/admin/admin-compte-edition-succes@1280.png` |
| admin-comptes-liste/defaut | R21 | prouvé | `captures/admin/admin-comptes-liste-defaut@1280.png` |
| admin-comptes-liste/acces-refuse | R30 | prouvé | `captures/admin/admin-comptes-liste-acces-refuse@1280.png` |
| admin-connexion/defaut | R12 | prouvé | `captures/admin/admin-connexion-defaut@1280.png` |
| admin-connexion/vide-soumis | R12 | prouvé | `captures/admin/admin-connexion-vide-soumis@1280.png` |
| admin-connexion/identifiants-incorrects | R12 | prouvé | `captures/admin/admin-connexion-identifiants-incorrects@1280.png` |
| admin-connexion/connecte | R12 | prouvé | `captures/admin/admin-connexion-connecte@1280.png` |
| admin-connexion/membre-connecte | D29 | prouvé | `captures/admin/admin-connexion-membre-connecte@1280.png` |
| admin-parametres-mot-de-passe/defaut | R26 | prouvé | `captures/admin/admin-parametres-mot-de-passe-defaut@1280.png` |
| admin-parametres-mot-de-passe/vide-soumis | R26 | prouvé | `captures/admin/admin-parametres-mot-de-passe-vide-soumis@1280.png` |
| admin-parametres-mot-de-passe/actuel-incorrect | R26 | prouvé | `captures/admin/admin-parametres-mot-de-passe-actuel-incorrect@1280.png` |
| admin-parametres-mot-de-passe/succes | R26 | prouvé | `captures/admin/admin-parametres-mot-de-passe-succes@1280.png` |
| admin-parametres-profil/defaut | R25 | prouvé | `captures/admin/admin-parametres-profil-defaut@1280.png` |
| admin-parametres-profil/vide-soumis | R25 | prouvé | `captures/admin/admin-parametres-profil-vide-soumis@1280.png` |
| admin-rappel-mot-de-passe/defaut | R15 | prouvé | `captures/admin/admin-rappel-mot-de-passe-defaut@1280.png` |
| admin-rappel-mot-de-passe/vide-soumis | R15 | prouvé | `captures/admin/admin-rappel-mot-de-passe-vide-soumis@1280.png` |
| admin-rappel-mot-de-passe/email-incorrect | R15 | prouvé | `captures/admin/admin-rappel-mot-de-passe-email-incorrect@1280.png` |
| bannissement/inexistant | R27 | prouvé | `captures/admin/bannissement-inexistant@1280.png` |
| activation/succes | R8 | prouvé | `captures/visiteur/activation-succes@1280.png` |
| activation/code-incorrect | R8 | prouvé | `captures/visiteur/activation-code-incorrect@1280.png` |
| connexion/defaut | R9 | prouvé | `captures/visiteur/connexion-defaut@1280.png` |
| connexion/vide-soumis | R10 | prouvé | `captures/visiteur/connexion-vide-soumis@1280.png` |
| connexion/identifiants-incorrects | R10 | prouvé | `captures/visiteur/connexion-identifiants-incorrects@1280.png` |
| connexion/connecte | R9 | prouvé | `captures/member/connexion-connecte@1280.png` |
| fiche-membre/defaut | R20 | prouvé | `captures/visiteur/fiche-membre-defaut@1280.png` |
| fiche-membre/inexistant | R20 | prouvé | `captures/visiteur/fiche-membre-inexistant@1280.png` |
| fiche-membre/sans-identifiant | D12 | prouvé | `captures/visiteur/fiche-membre-sans-identifiant@1280.png` |
| inscription/defaut | R1 | prouvé | `captures/visiteur/inscription-defaut@1280.png` |
| inscription/vide-soumis | R1 | prouvé | `captures/visiteur/inscription-vide-soumis@1280.png` |
| inscription/email-invalide | R2 | prouvé | `captures/visiteur/inscription-email-invalide@1280.png` |
| inscription/mot-de-passe-invalide | R3 | prouvé | `captures/visiteur/inscription-mot-de-passe-invalide@1280.png` |
| inscription/email-deja-pris | R4 | prouvé | `captures/visiteur/inscription-email-deja-pris@1280.png` |
| inscription/identifiant-deja-pris | R4 | prouvé | `captures/visiteur/inscription-identifiant-deja-pris@1280.png` |
| inscription/succes | R6 | prouvé | `captures/visiteur/inscription-succes@1280.png` |
| nouveau-mot-de-passe/defaut | R19 | prouvé | `captures/member/nouveau-mot-de-passe-defaut@1280.png` |
| nouveau-mot-de-passe/vide-soumis | R19 | prouvé | `captures/member/nouveau-mot-de-passe-vide-soumis@1280.png` |
| nouveau-mot-de-passe/actuel-incorrect | R19 | prouvé | `captures/member/nouveau-mot-de-passe-actuel-incorrect@1280.png` |
| nouveau-mot-de-passe/nouveau-invalide | R3 | prouvé | `captures/member/nouveau-mot-de-passe-nouveau-invalide@1280.png` |
| nouveau-mot-de-passe/succes | R19 | prouvé | `captures/member/nouveau-mot-de-passe-succes@1280.png` |
| profil/defaut | R16 | prouvé | `captures/member/profil-defaut@1280.png` |
| profil/nom-vide | R16 | prouvé | `captures/member/profil-nom-vide@1280.png` |
| profil/webpage-invalide | D15 | prouvé | `captures/member/profil-webpage-invalide@1280.png` |
| profil/succes | R16 | prouvé | `captures/member/profil-succes@1280.png` |
| rappel-mot-de-passe/defaut | R14 | prouvé | `captures/visiteur/rappel-mot-de-passe-defaut@1280.png` |
| rappel-mot-de-passe/vide-soumis | R14 | prouvé | `captures/visiteur/rappel-mot-de-passe-vide-soumis@1280.png` |
| rappel-mot-de-passe/email-invalide | R2 | prouvé | `captures/visiteur/rappel-mot-de-passe-email-invalide@1280.png` |
| rappel-mot-de-passe/email-inconnu | R14 | prouvé | `captures/visiteur/rappel-mot-de-passe-email-inconnu@1280.png` |
| rappel-mot-de-passe/succes | R14 | prouvé | `captures/visiteur/rappel-mot-de-passe-succes@1280.png` |
| admin-bannis-liste/defaut | R29 | non testé | suppose au moins un compte banni : le seul bannissement du passage (T123) a été levé par T133 avant les scénarios |
| IP-ban (essai de la session) | RA-01_user_registration-11, D6, R5 | prouvé (défaut) | essai refait par la session pour trancher T127/T128 : compte jetable créé depuis `192.168.64.1`, banni par `user-ban.php` ; `user_ban.ipaddr` lu en base `HEX = 313932A9313638A93634A931` (chaque point stocké `0xA9` et non `0x2E`, colonne `armscii8`) ; une inscription depuis la même adresse réussit ensuite (lien d'activation affiché, ligne créée) : le bannissement par IP ne correspond jamais ; bannissement levé ensuite (`user_ban` vide) |
