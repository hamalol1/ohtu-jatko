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

*** Keywords ***
Prepare Test Server
    ${base_url}=    Start App Server
    Set Suite Variable    ${BASE_URL}    ${base_url}

Open Fresh Page
    New Browser    chromium    headless=True
    New Context
    New Page    ${BASE_URL}
