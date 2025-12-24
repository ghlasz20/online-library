document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("mainForm");
  const successBox = document.getElementById("formSuccess");
  const errorBox = document.getElementById("formError");

  // التحقق من وجود النموذج قبل إضافة الحدث
  if (!form) return;

  form.addEventListener("submit", async (e) => {
    e.preventDefault(); // يمنع إعادة تحميل الصفحة

    const formData = new FormData(form);

    const data = {
      fullName: formData.get("fullName"),
      email: formData.get("email"),
      phone: formData.get("phone"),
      requestType: formData.get("requestType"),
      bookTitle: formData.get("bookTitle"),
      author: formData.get("author"),
      details: formData.get("details"),
      agree: formData.get("agree")
    };

    try {
      const response = await fetch("/api/submit", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
      });

      const result = await response.json();

      if (response.ok) {
        successBox.textContent = result.message;
        successBox.style.display = "block";
        errorBox.style.display = "none";
        form.reset();
      } else {
        errorBox.textContent = result.message;
        errorBox.style.display = "block";
        successBox.style.display = "none";
      }

    } catch (err) {
      errorBox.textContent = "❌ تعذر الاتصال بالسيرفر";
      errorBox.style.display = "block";
      successBox.style.display = "none";
    }
  });
});

