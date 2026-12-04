from pathlib import Path
from playwright.sync_api import sync_playwright
url=Path(__file__).with_name('index.html').resolve().as_uri()
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    context=browser.new_context(viewport={'width':1280,'height':850},offline=True)
    page=context.new_page(); errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url))
    page.set_content(Path(__file__).with_name('index.html').read_text(encoding='utf-8'));  page.locator('#calculate').click(); assert '45 kN·m' in page.locator('#results').inner_text(); assert '10.546875 mm' in page.locator('#results').inner_text()
    page.screenshot(path='/mnt/data/Engineering_Calculator_preview.png',full_page=True)
    page.locator('#field-type').select_option('point');page.locator('#calculate').click();assert '2.8125 mm' in page.locator('#results').inner_text()
    page.locator('#language').click();assert page.locator('html').get_attribute('dir')=='rtl';assert 'خیز وسط دهانه' in page.locator('#results').inner_text()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path='/mnt/data/Engineering_Calculator_mobile.png',full_page=True)
    page.locator('#language').click();page.get_by_role('button',name='Rectangle section').click();page.locator('#calculate').click();assert '450,000,000 mm⁴' in page.locator('#results').inner_text()
    page.get_by_role('button',name='Hollow circle').click();page.locator('#field-di').fill('220');page.locator('#calculate').click();assert 'Inner dimensions' in page.locator('#results').inner_text()
    page.locator('#reset').click();assert page.locator('#field-di').input_value()=='180'
    assert not errors,errors;assert not any(r.startswith(('http://','https://')) for r in requests),requests
    browser.close(); print('PASS: offline Chromium, default beam, point load, language toggle/RTL, 390px mobile layout, rectangle, invalid geometry, reset, no JavaScript errors, no network requests.')
