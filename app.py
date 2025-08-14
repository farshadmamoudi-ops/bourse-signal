import streamlit as st
import finpy_tse as tse
import pandas as pd
import datetime

st.title("سیگنال‌ساز و تحلیل‌گر اتوماتیک بورس ایران")

symbol = st.text_input("نماد سهام رو وارد کن (مثل فارس):", "فارس")

if st.button("تحلیل کن و سیگنال بده"):
    try:
            end_date = datetime.date.today()
                    start_date = end_date - datetime.timedelta(days=100)
                            data = tse.Get_Price_History(stock=symbol, start_date=start_date.strftime('%Y-%m-%d'), end_date=end_date.strftime('%Y-%m-%d'), ignore_date=True, adjust_price=True, show_weekday=True, double_date=True)

                                    if data.empty:
                                                st.error("داده‌ای پیدا نشد. نماد درست وارد کن.")
                                                        else:
                                                                    st.subheader("داده‌های اخیر:")
                                                                                st.dataframe(data.tail(10))

                                                                                            data['MA50'] = data['Adj Close'].rolling(window=50).mean()
                                                                                                        last_price = data['Adj Close'].iloc[-1]
                                                                                                                    ma50 = data['MA50'].iloc[-1]

                                                                                                                                st.subheader("تحلیل:")
                                                                                                                                            st.write(f"قیمت فعلی: {last_price}")
                                                                                                                                                        st.write(f"میانگین متحرک ۵۰ روزه: {ma50}")

                                                                                                                                                                    if last_price > ma50:
                                                                                                                                                                                    st.success("سیگنال: خرید (روند صعودی)")
                                                                                                                                                                                                elif last_price < ma50:
                                                                                                                                                                                                                st.warning("سیگنال: فروش (روند نزولی)")
                                                                                                                                                                                                                            else:
                                                                                                                                                                                                                                            st.info("سیگنال: خنثی")

                                                                                                                                                                                                                                                        st.subheader("چارت:")
                                                                                                                                                                                                                                                                    chart_data = data[['Adj Close', 'MA50']].tail(50)
                                                                                                                                                                                                                                                                                st.line_chart(chart_data)
                                                                                                                                                                                                                                                                                    except Exception as e:
                                                                                                                                                                                                                                                                                            st.error(f"خطا: {e}. اینترنت چک کن.")

                                                                                                                                                                                                                                                                                            st.write("سیگنال‌ها تضمینی نیستن – برای تست استفاده کن!"