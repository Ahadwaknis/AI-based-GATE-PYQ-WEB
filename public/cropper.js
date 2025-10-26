let cropper;
const imageUpload = document.getElementById("imageUpload");
const cropModal = document.getElementById("cropModal");
const cropImage = document.getElementById("cropImage");
const avatar = document.getElementById("avatar");
const cropButton = document.querySelector(".btn-save");

const user = JSON.parse(localStorage.getItem("currentUser"));

// Load saved avatar from user object
if (user && user.avatar) {
  avatar.src = user.avatar;
}

imageUpload.addEventListener("change", (e) => {
  const file = e.target.files[0];
  if (!file) return;

  const reader = new FileReader();
  reader.onload = () => {
    cropImage.src = reader.result;
    cropModal.style.display = "flex";

    if (cropper) cropper.destroy();
    cropper = new Cropper(cropImage, {
      aspectRatio: 1,
      viewMode: 1,
      autoCropArea: 1,
    });

    cropButton.style.display = "inline-block";
  };
  reader.readAsDataURL(file);
});

window.cropAndSave = function () {
  if (!cropper) return;

  const canvas = cropper.getCroppedCanvas({
    width: 200,
    height: 200,
  });

  const croppedImage = canvas.toDataURL("image/png");
  avatar.src = croppedImage;

  // Save avatar in currentUser object
  if (user) {
    user.avatar = croppedImage;
    localStorage.setItem("currentUser", JSON.stringify(user));
  }

  cropper.destroy();
  cropper = null;
  cropModal.style.display = "none";
  cropButton.style.display = "none";
};
