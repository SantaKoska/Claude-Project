# Adhithi Thozhilali: client presentation narration

Voice: Gemini TTS, Charon (gemini-3.8-flash-tts), generated in five sections with `tools/tts_gemini.py` and joined.
Style notes sent with each section (as DIRECTOR'S NOTES, not read aloud):
Speak as a confident, warm, professional presenter pitching a government project to senior officials. Clear, steady, unhurried pace, with a natural Indian English accent. A short pause after every sentence and a longer pause between paragraphs. Sound credible and calm, never salesy.

## Text
Kerala is home to an estimated thirty lakh guest workers from other states. They build our homes, work on our farms, and keep our cities running. But today, when we hire them, we know almost nothing about who they are.

A family that hires a worker to clean their house has no ID, no address, and no history. They have no way to know if the person has a criminal record. The police cannot see who is working where. And the workers are exploited too. A hirer pays twelve hundred rupees for a day's work, but an agent keeps three or four hundred, and the worker gets around eight hundred. When something goes wrong, neither side has anyone to complain to.

Adhithi Thozhilali is a single, government-backed portal. Every guest worker who wants to work in Kerala registers here. Kerala Police verifies them. Only verified workers get a digital Work Card, and only then can citizens and government agencies hire them, directly.

A worker registers on their own phone, in their own language, with voice help for people who cannot read. Or they can register with help at any Akshaya centre, labour camp, or railway station help-desk. They log in with a mobile OTP, verify their identity with Aadhaar, and add their skills, languages, home-state address and Kerala address.

The application goes automatically to the police station that covers the worker's Kerala address. The officer checks the crime-records network, CCTNS, and the system sends a verification request to the police in the worker's home state. Once everything is clear, the worker gets a digital Work Card with a QR code. Anyone, a hirer or a police officer on patrol, can scan it and instantly see whether the worker is verified. Verification is renewed every year.

Now, say I need someone to clean my house today. I open the portal, type my requirement, and choose whether I prefer a female or male worker. The map shows verified workers near my location. On each profile I can see that their Aadhaar is verified, that they are police-cleared, their languages, their ratings, and their full work history on the platform. I book. The worker gets the offer by SMS or app notification and accepts.

Government departments, local bodies and public sector firms can do the same at scale. They post a short-term or daily-wage work order, pick a team of verified workers nearby, mark attendance, and pay wages through direct benefit transfer.

Because hiring is direct, the payment is too. The wage goes straight from the hirer to the worker's own bank or UPI account. The Labour Department sets a minimum wage, and both sides see exactly what is paid. Nobody takes a cut in the middle.

Both sides have a grievance cell. A worker can complain about unpaid wages or harassment. A hirer can report misconduct. Every complaint has a deadline, is tracked, and is escalated automatically, to the District Labour Officer, and to the police if it is a criminal matter. Two-way ratings keep both sides accountable.

Here is how we build it. The frontend is a single Next.js application with separate areas for workers, hirers, agencies, police and the Labour Department. The worker app is a lightweight progressive web app that works on low-cost phones and slow networks. All requests go through a secure API gateway built with Python and FastAPI, with OTP login and role-based access. Behind it are modules for identity, the worker registry, verification, location-based search, jobs, payments, attendance, grievances and notifications. Background tasks run on Celery and Redis. Data lives in PostgreSQL with PostGIS for location search. Aadhaar numbers are kept in a separate, encrypted Aadhaar Data Vault, and every profile view is recorded in an audit log.

Every outside system sits behind its own adapter: Aadhaar verification, the CCTNS crime records, home-state police, e-Shram, UPI payments and SMS. In this prototype, those adapters return realistic fake data. We have generated two thousand fake workers across all fourteen districts, along with hirers, agencies and police stations. No real personal data is used. For the pilot, we simply swap each fake adapter for the real government system.

Privacy is built in. Hirers see only a masked Aadhaar number and a simple police-verified status. Full identity and case details are visible only to authorised police officers, and every access is logged, in line with the Aadhaar Act and the Digital Personal Data Protection Act.

We propose to start with a pilot in Ernakulam, expand to all fourteen districts, and then make registration mandatory for guest workers. Adhithi Thozhilali: safer homes for Kerala, fair wages for every worker, and a clear view for the police. Thank you.
