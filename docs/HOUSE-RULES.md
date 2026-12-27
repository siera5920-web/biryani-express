# House rules of Biryani Express

Biryani Express is a made-up company for this course. All prices, times and people are invented. The code, the tests and the labs follow the rules on this page, so if a rule changes, change it here first.

## 1. Delivery and bill
1.1 We deliver in Islamabad (sectors E, F, G and I), DHA and Bahria Town.
1.2 We promise 45 minutes from the moment an order is confirmed.
1.3 If an order will be more than 10 minutes late, the customer gets a message.
1.4 Delivery costs Rs 100. It is free when the food bill is Rs 1,500 or more.
1.5 Free delivery is decided on the food bill *before* a coupon is taken off.

## 2. Menu
| Item | Price |
|---|---|
| Chicken Biryani, single | Rs 450 |
| Beef Biryani, single | Rs 520 |
| Family Deal: 2 chicken, 2 beef, 4 raita, 1 kheer | Rs 1,650 |
| Shami Kebab, each | Rs 120 |
| Raita | Rs 80 |
| Kheer | Rs 180 |
| Mint Margarita | Rs 220 |
| Soft Drink | Rs 100 |

## 3. Promotions
3.1 A coupon takes at most 20% off the food bill, never off the delivery.
3.2 One coupon per order. RESULT20 (20%) is valid on Result Day only and is switched on by a feature flag.
3.3 The Rs 99 flash sale has 500 plates. Plate number 501 does not exist.
3.4 Party trays are cooked one per time slot. A slot can be booked once.

## 4. Changes
4.1 A new price is proposed by the kitchen manager and approved by the owner. Developers cannot change a price in production.
4.2 Nobody approves their own change.
4.3 From three days before Eid until the day after, only repairs go live (release freeze).

## 5. Privacy
5.1 Phone numbers and addresses are shown only to the rider of that order. The kitchen board never shows them.
5.2 In class we use only test data: "Test Customer", phone 0300-0000000. Never a real person.
5.3 Practice keys start with `BXPAY-`. Never put a real key, or anything that looks like one, into this repository.

## 6. How fast is good enough?
6.1 An order counts as good when it is confirmed within 2 seconds.
6.2 Target: 99.5% good orders over 30 days.
6.3 A new order must reach the kitchen as a ticket within 60 seconds.
