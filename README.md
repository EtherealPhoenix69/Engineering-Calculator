# Engineering Calculator

**Version 1.0.0** · Bilingual (English / فارسی) · Offline · Browser-based

A standalone engineering calculator developed by Mohammad Reza Yahyapour for educational structural engineering calculations. No installation, external libraries, tracking, or network connection is required to use the application.

## Quick start

1. Download the source archive using **Code → Download ZIP**.
2. Extract the archive and open `index.html` in a modern browser.
3. Choose a module, enter values in the stated units, and calculate.
4. Use the language switch for Persian or English, or the print button to save a PDF through the browser.

## Modules

| Module | Outputs |
|---|---|
| Scientific arithmetic | Two-operand arithmetic, powers, roots, trigonometric and logarithmic functions |
| Rectangle and circle | Area, second moments of area, section moduli, radii of gyration |
| Hollow rectangle and circle | Corresponding properties for idealized concentric hollow sections |
| Axial stress and deformation | Stress, strain, axial displacement |
| Simply supported beam | Support reaction, maximum bending moment, midspan deflection for full-span UDL or central point force |
| Unit conversion | Selected engineering unit conversions |

## Validation example

A simply supported beam with a 6 m span, full-span UDL of 10 kN/m, E = 200 GPa and I = 80,000,000 mm⁴ gives:

- Reaction at each support: 30 kN
- Maximum bending moment: 45 kN·m
- Midspan deflection: 10.546875 mm

## Tests

Run `node test.mjs` with Node.js. The original v1.0.0 test suite contains 20 numerical and invalid-input cases, all passed locally. The optional `browser_test.py` is the original Playwright smoke test; it assumes Chromium at `/usr/bin/chromium` and screenshot paths under `/mnt/data`. Adjust these paths for your environment. The browser application itself requires neither Node nor Python.

## Engineering limitations

Educational use only. Independently verify all calculations before engineering use. Beam calculations assume small deflections, linear elasticity, constant EI, and ideal simple supports. Section properties assume idealized geometry. No automatic self-weight, code compliance checks, or load combinations. Displayed results may be rounded.

## راهنمای فارسی

فایل ZIP مخزن را دانلود و استخراج کنید و فایل index.html را با مرورگر باز کنید. دکمه تغییر زبان، رابط فارسی را فعال می‌کند. واحدها کنار ورودی‌ها مشخص هستند. برای ذخیره نتایج، از چاپ مرورگر و گزینه Save as PDF استفاده کنید. نرم‌افزار آموزشی است و جایگزین کنترل مستقل محاسبات و الزامات آیین‌نامه‌ای نیست.

## Author

Mohammad Reza Yahyapour — [Personal website](https://mryahyapour.wordpress.com/) · [ORCID](https://orcid.org/0009-0001-4103-0586)

## License

A software license has not yet been selected. Public repository visibility does not grant an open-source license.
