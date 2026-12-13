*** Settings ***
Library           Browser
Library           ${CURDIR}${/}app_server.py
Suite Setup       Prepare Test Server
Suite Teardown    Stop App Server
Test Setup        Open Fresh Page
Test Teardown     Close Browser

*** Test Cases ***
Human Vs Human Can Play And Update Score
    Select Options By    css=#pelimuoto    value    a
    Click    text=Aloita peli
    Get Text    text=Ihminen vastaan ihminen

    Select Options By    css=#eka    value    k
    Select Options By    css=#toka    value    s
    Click    text=Pelaa kierros

    ${score}=    Get Text    css=.score
    Should Contain    ${score}    Eka: 1
    Should Contain    ${score}    Toka: 0
    Should Contain    ${score}    Tasapelit: 0
    ${last_round}=    Get Text    css=.last-round
    Should Contain    ${last_round}    Eka: Kivi
    Should Contain    ${last_round}    Toka: Sakset

Human Vs Ai Can Play And Update Score
    Select Options By    css=#pelimuoto    value    b
    Click    text=Aloita peli
    Get Text    text=Ihminen vastaan tekoäly

    Select Options By    css=#eka    value    k
    Click    text=Pelaa kierros

    ${score}=    Get Text    css=.score
    Should Contain    ${score}    Eka: 0
    Should Contain    ${score}    Toka: 1
    Should Contain    ${score}    Tasapelit: 0
    ${last_round}=    Get Text    css=.last-round
    Should Contain    ${last_round}    Eka: Kivi
    Should Contain    ${last_round}    Toka: Paperi

Enhanced Ai Mode Can Be Selected And Played
    Select Options By    css=#pelimuoto    value    c
    Click    text=Aloita peli
    Get Text    text=Ihminen vastaan parannettu tekoäly

    Select Options By    css=#eka    value    s
    Click    text=Pelaa kierros

    ${score}=    Get Text    css=.score
    Should Contain    ${score}    Eka: 0
    Should Contain    ${score}    Toka: 1

Match Ends At Three-Nil
    Select Options By    css=#pelimuoto    value    b
    Click    text=Aloita peli
    Get Text    text=Ihminen vastaan tekoäly

    FOR    ${move}    IN    s    k    p
        Select Options By    css=#eka    value    ${move}
        Click    text=Pelaa kierros
    END

    ${score}=    Get Text    css=.score
    Should Contain    ${score}    Eka: 3
    Should Contain    ${score}    Toka: 0
    ${winner}=    Get Text    css=.winner
    Should Contain    ${winner}    Ottelun voittaja: Eka pelaaja
    ${move_form_count}=    Get Element Count    css=form[action='/siirto']
    Should Be Equal As Integers    ${move_form_count}    0
    Get Text    text=Aloita uusi peli

Ai Wins At Nil-Three
    Select Options By    css=#pelimuoto    value    b
    Click    text=Aloita peli

    FOR    ${move}    IN    k    p    s
        Select Options By    css=#eka    value    ${move}
        Click    text=Pelaa kierros
    END

    ${score}=    Get Text    css=.score
    Should Contain    ${score}    Eka: 0
    Should Contain    ${score}    Toka: 3
    ${winner}=    Get Text    css=.winner
    Should Contain    ${winner}    Ottelun voittaja: Tekoäly
    ${move_form_count}=    Get Element Count    css=form[action='/siirto']
    Should Be Equal As Integers    ${move_form_count}    0

Match Ends At Three-One
    Select Options By    css=#pelimuoto    value    b
    Click    text=Aloita peli

    FOR    ${move}    IN    s    k    s    s
        Select Options By    css=#eka    value    ${move}
        Click    text=Pelaa kierros
    END

    ${score}=    Get Text    css=.score
    Should Contain    ${score}    Eka: 3
    Should Contain    ${score}    Toka: 1
    ${winner}=    Get Text    css=.winner
    Should Contain    ${winner}    Ottelun voittaja: Eka pelaaja
    ${move_form_count}=    Get Element Count    css=form[action='/siirto']
    Should Be Equal As Integers    ${move_form_count}    0

Match Continues At Three-Two And Ends At Four-Two
    Select Options By    css=#pelimuoto    value    b
    Click    text=Aloita peli

    FOR    ${move}    IN    s    k    s    k    k
        Select Options By    css=#eka    value    ${move}
        Click    text=Pelaa kierros
    END

    ${score}=    Get Text    css=.score
    Should Contain    ${score}    Eka: 3
    Should Contain    ${score}    Toka: 2
    ${move_form_count}=    Get Element Count    css=form[action='/siirto']
    Should Be Equal As Integers    ${move_form_count}    1

    Select Options By    css=#eka    value    p
    Click    text=Pelaa kierros
    ${score}=    Get Text    css=.score
    Should Contain    ${score}    Eka: 4
    Should Contain    ${score}    Toka: 2
    ${winner}=    Get Text    css=.winner
    Should Contain    ${winner}    Ottelun voittaja: Eka pelaaja
    ${move_form_count}=    Get Element Count    css=form[action='/siirto']
    Should Be Equal As Integers    ${move_form_count}    0

Round History Lists Outcomes And Resets With New Game
    Select Options By    css=#pelimuoto    value    a
    Click    text=Aloita peli

    Select Options By    css=#eka    value    k
    Select Options By    css=#toka    value    s
    Click    text=Pelaa kierros
    Select Options By    css=#eka    value    s
    Select Options By    css=#toka    value    s
    Click    text=Pelaa kierros
    Select Options By    css=#eka    value    k
    Select Options By    css=#toka    value    p
    Click    text=Pelaa kierros

    ${round_one}=    Get Text    css=#round-history tr[data-round="1"]
    Should Contain    ${round_one}    Kivi
    Should Contain    ${round_one}    Sakset
    Should Contain    ${round_one}    Eka pelaaja voitti
    ${round_two}=    Get Text    css=#round-history tr[data-round="2"]
    Should Contain    ${round_two}    Tasapeli
    ${round_three}=    Get Text    css=#round-history tr[data-round="3"]
    Should Contain    ${round_three}    Kivi
    Should Contain    ${round_three}    Paperi
    Should Contain    ${round_three}    Toka pelaaja voitti

    Click    text=Aloita uusi peli
    ${remaining_rounds}=    Get Element Count    css=#round-history tbody tr
    Should Be Equal As Integers    ${remaining_rounds}    0
    ${history}=    Get Text    css=.history
    Should Contain    ${history}    Ei vielä pelattuja kierroksia

*** Keywords ***
Prepare Test Server
    ${base_url}=    Start App Server
    Set Suite Variable    ${BASE_URL}    ${base_url}

Open Fresh Page
    New Browser    chromium    headless=True
    New Context
    New Page    ${BASE_URL}
