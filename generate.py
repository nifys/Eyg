from pathlib import Path
from textwrap import dedent


def write(path, content):
    file = Path(path)
    file.parent.mkdir(parents=True, exist_ok=True)

    file.write_text(
        dedent(content).strip() + "\n",
        encoding="utf-8"
    )

    print("Created:", path)


K = "app/src/main/java/com/eyes/pet/"
R = "app/src/main/res/"


# ==========================================================
# GRADLE
# ==========================================================

write("settings.gradle.kts", r'''
pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}

dependencyResolutionManagement {
    repositoriesMode.set(
        RepositoriesMode.FAIL_ON_PROJECT_REPOS
    )

    repositories {
        google()
        mavenCentral()
    }
}

rootProject.name = "EYES"
include(":app")
''')


write("build.gradle.kts", r'''
plugins {
    id("com.android.application") version "9.1.1" apply false

    id("org.jetbrains.kotlin.plugin.compose") version "2.2.10" apply false
}
''')


write("gradle.properties", r'''
org.gradle.jvmargs=-Xmx3072m -Dfile.encoding=UTF-8
android.useAndroidX=true
kotlin.code.style=official
org.gradle.parallel=true
''')


write("app/build.gradle.kts", r'''
plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.plugin.compose")
}

android {
    namespace = "com.eyes.pet"
    compileSdk = 37

    defaultConfig {
        applicationId = "com.eyes.pet"

        minSdk = 29
        targetSdk = 37

        versionCode = 1
        versionName = "0.1"
    }

    buildFeatures {
        compose = true
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }

    buildTypes {
        release {
            isMinifyEnabled = false
        }
    }
}

dependencies {
    implementation(
        platform("androidx.compose:compose-bom:2025.05.01")
    )

    implementation("androidx.core:core-ktx:1.16.0")

    implementation(
        "androidx.activity:activity-compose:1.10.1"
    )

    implementation("androidx.compose.ui:ui")

    implementation(
        "androidx.compose.foundation:foundation"
    )

    implementation(
        "androidx.compose.material3:material3"
    )

    implementation(
        "androidx.lifecycle:lifecycle-runtime-compose:2.9.0"
    )

    implementation(
        "org.jetbrains.kotlinx:kotlinx-coroutines-android:1.10.2"
    )
}
''')


# ==========================================================
# MANIFEST
# ==========================================================

write("app/src/main/AndroidManifest.xml", r'''
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <application
        android:allowBackup="true"
        android:label="@string/app_name"
        android:icon="@drawable/ic_eyes"
        android:roundIcon="@drawable/ic_eyes"
        android:supportsRtl="true"
        android:theme="@style/Theme.Eyes">

        <activity
            android:name=".MainActivity"
            android:exported="true">

            <intent-filter>
                <action android:name="android.intent.action.MAIN" />

                <category
                    android:name="android.intent.category.LAUNCHER" />
            </intent-filter>

        </activity>

        <receiver
            android:name=".widget.EyesWidget"
            android:exported="false">

            <intent-filter>
                <action
                    android:name="android.appwidget.action.APPWIDGET_UPDATE" />
            </intent-filter>

            <meta-data
                android:name="android.appwidget.provider"
                android:resource="@xml/eyes_widget_info" />

        </receiver>

    </application>

</manifest>
''')


# ==========================================================
# RESOURCES
# ==========================================================

write(R + "values/strings.xml", r'''
<resources>

    <string name="app_name">EYES</string>

    <string name="widget_description">
        Маленький живой питомец
    </string>

    <string name="eyes_description">
        Открыть EYES
    </string>

</resources>
''')


write(R + "values/themes.xml", r'''
<resources>

    <style
        name="Theme.Eyes"
        parent="android:style/Theme.Material.NoActionBar">

        <item name="android:windowBackground">#08090B</item>

        <item name="android:statusBarColor">#08090B</item>

        <item name="android:navigationBarColor">#08090B</item>

        <item name="android:windowLightStatusBar">false</item>

    </style>

</resources>
''')


# ==========================================================
# VECTOR ICON
# ==========================================================

write(R + "drawable/ic_eyes.xml", r'''
<vector
    xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">

    <path
        android:fillColor="#000000"
        android:pathData="M0,0 H108 V108 H0 Z" />

    <path
        android:fillColor="#FFFFFF"
        android:pathData="
        M31,25
        C17,25 12,38 13,55
        C14,73 22,82 34,81
        C47,80 52,67 51,51
        C50,35 44,25 31,25 Z" />

    <path
        android:fillColor="#FFFFFF"
        android:pathData="
        M76,24
        C63,24 56,36 56,53
        C56,70 62,82 75,82
        C89,82 96,69 95,52
        C94,35 88,24 76,24 Z" />

    <path
        android:fillColor="#303034"
        android:pathData="
        M36,38
        C28,38 25,45 25,55
        C25,65 29,71 36,71
        C43,71 47,64 47,55
        C47,45 43,38 36,38 Z" />

    <path
        android:fillColor="#303034"
        android:pathData="
        M71,37
        C64,37 60,44 60,54
        C60,64 64,71 71,71
        C79,71 83,64 83,54
        C83,44 79,37 71,37 Z" />

</vector>
''')


# ==========================================================
# WIDGET RESOURCES
# ==========================================================

write(R + "xml/eyes_widget_info.xml", r'''
<appwidget-provider
    xmlns:android="http://schemas.android.com/apk/res/android"

    android:minWidth="110dp"
    android:minHeight="110dp"

    android:minResizeWidth="50dp"
    android:minResizeHeight="50dp"

    android:targetCellWidth="2"
    android:targetCellHeight="2"

    android:updatePeriodMillis="1800000"

    android:initialLayout="@layout/widget_eyes"

    android:previewImage="@drawable/ic_eyes"

    android:resizeMode="horizontal|vertical"

    android:widgetCategory="home_screen"

    android:description="@string/widget_description" />
''')


write(R + "layout/widget_eyes.xml", r'''
<FrameLayout
    xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/widget_root"
    android:layout_width="match_parent"
    android:layout_height="match_parent">

    <ImageView
        android:id="@+id/widget_image"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:scaleType="fitCenter"
        android:src="@drawable/ic_eyes"
        android:contentDescription="@string/eyes_description" />

</FrameLayout>
''')


# ==========================================================
# EMOTIONS
# ==========================================================

write(K + "emotions/Emotion.kt", r'''
package com.eyes.pet.emotions

enum class Emotion(val title: String) {

    HAPPY("Счастливый"),

    SAD("Грустный"),

    SLEEPY("Сонный"),

    ANGRY("Злой"),

    CURIOUS("Любопытный"),

    SCARED("Испуганный"),

    EXCITED("В восторге"),

    BORED("Скучающий"),

    CRYING("Плачет"),

    SURPRISED("Удивлённый"),

    SHY("Смущённый"),

    CONFUSED("Растерянный")
}
''')


# ==========================================================
# APPEARANCE MODEL
# ==========================================================

write(K + "eyes/EyeStyle.kt", r'''
package com.eyes.pet.eyes

data class EyeStyle(

    val background: Int = 0xFF000000.toInt(),

    val pupilScale: Float = 1f,

    val eyeScale: Float = 1f,

    val spacing: Float = 1f,

    val tilt: Float = 0f

)
''')


# ==========================================================
# STORAGE
# ==========================================================

write(K + "storage/EyesStorage.kt", r'''
package com.eyes.pet.storage

import android.content.Context
import android.graphics.Color
import com.eyes.pet.eyes.EyeStyle

class EyesStorage(context: Context) {

    private val prefs = context.applicationContext
        .getSharedPreferences(
            "eyes_appearance",
            Context.MODE_PRIVATE
        )

    fun load(): EyeStyle {

        val color = prefs.getInt(
            "background",
            Color.BLACK
        )

        return EyeStyle(

            background = if (color == Color.WHITE) {
                Color.BLACK
            } else {
                color
            },

            pupilScale = prefs.getFloat(
                "pupil",
                1f
            ),

            eyeScale = prefs.getFloat(
                "eye",
                1f
            ),

            spacing = prefs.getFloat(
                "spacing",
                1f
            ),

            tilt = prefs.getFloat(
                "tilt",
                0f
            )
        )
    }

    fun save(style: EyeStyle) {

        if (style.background == Color.WHITE) {
            return
        }

        prefs.edit()
            .putInt("background", style.background)
            .putFloat("pupil", style.pupilScale)
            .putFloat("eye", style.eyeScale)
            .putFloat("spacing", style.spacing)
            .putFloat("tilt", style.tilt)
            .apply()
    }
}
''')


# ==========================================================
# ANIMATION FRAME
# ==========================================================

write(K + "animation/EyeFrame.kt", r'''
package com.eyes.pet.animation

import com.eyes.pet.emotions.Emotion

data class EyeFrame(

    val emotion: Emotion = Emotion.CURIOUS,

    val gazeX: Float = 0f,

    val gazeY: Float = 0f,

    val leftOpen: Float = 1f,

    val rightOpen: Float = 1f,

    val divergence: Float = 0f,

    val time: Float = 0f
)
''')


# ==========================================================
# ANIMATION ENGINE
# ==========================================================

write(K + "animation/EyesEngine.kt", r'''
package com.eyes.pet.animation

import com.eyes.pet.emotions.Emotion

import kotlin.math.PI
import kotlin.math.exp
import kotlin.math.sin
import kotlin.random.Random

class EyesEngine {

    private var x = 0f
    private var y = 0f

    private var targetX = 0f
    private var targetY = 0f

    private var nextLook = 0L

    private var nextBlink = 1700L

    private var blinkStart = -10000L

    private var wink = 0

    private var lastFrame = -1L

    private var touchUntil = -1L

    private var specialUntil = -1L

    private var special = 0

    private var nextSpecial = 15000L

    var emotion: Emotion = Emotion.CURIOUS

    fun touch(
        normalizedX: Float,
        normalizedY: Float,
        time: Long
    ) {
        targetX = normalizedX.coerceIn(-1f, 1f)

        targetY = normalizedY.coerceIn(-1f, 1f)

        touchUntil = time + 900L
    }

    fun frame(now: Long): EyeFrame {

        val dt = if (lastFrame < 0L) {
            0.016f
        } else {
            ((now - lastFrame) / 1000f)
                .coerceIn(0f, 0.1f)
        }

        lastFrame = now

        val touching = now < touchUntil

        if (!touching && now >= nextLook) {

            if (Random.nextFloat() < 0.25f) {

                targetX = 0f
                targetY = 0f

            } else {

                targetX = Random.nextFloat() * 2f - 1f

                targetY = Random.nextFloat() * 1.4f - 0.7f
            }

            nextLook = now + Random.nextLong(
                900L,
                3900L
            )
        }

        if (now >= nextBlink) {

            blinkStart = now

            wink = when (Random.nextInt(12)) {
                0 -> 1
                1 -> 2
                else -> 0
            }

            nextBlink = now + Random.nextLong(
                2300L,
                6900L
            )
        }

        if (now >= nextSpecial && !touching) {

            special = Random.nextInt(1, 5)

            specialUntil = now + Random.nextLong(
                800L,
                1600L
            )

            nextSpecial = now + Random.nextLong(
                25000L,
                90000L
            )
        }

        val t = now / 1000f

        val activeEmotion = when {

            touching -> Emotion.HAPPY

            now < specialUntil && special == 1 ->
                Emotion.SURPRISED

            now < specialUntil && special == 2 ->
                Emotion.SHY

            else -> emotion
        }

        var tx = targetX
        var ty = targetY

        if (!touching) {

            when (activeEmotion) {

                Emotion.HAPPY -> {
                    tx += sin(t * 4f) * 0.15f
                }

                Emotion.EXCITED -> {
                    tx = sin(t * 7f) * 0.7f
                    ty = sin(t * 9f) * 0.35f
                }

                Emotion.SAD,
                Emotion.CRYING -> {
                    ty = 0.85f
                }

                Emotion.SURPRISED,
                Emotion.ANGRY -> {
                    tx = 0f
                    ty = 0f
                }

                Emotion.SCARED -> {
                    tx = sin(t * 35f) * 0.12f
                    ty = -0.15f
                }

                Emotion.SHY -> {
                    tx = -0.75f
                    ty = 0.8f
                }

                Emotion.BORED -> {
                    tx = sin(t * 0.65f)
                    ty = 0.15f
                }

                Emotion.CONFUSED -> {
                    tx = sin(t * 1.8f) * 0.65f
                }

                Emotion.SLEEPY -> {
                    tx = 0f
                    ty = 0.6f
                }

                Emotion.CURIOUS -> {
                    tx += sin(t * 2f) * 0.06f
                }
            }
        }

        val speed = if (touching) 18f else 8f

        val smoothing = 1f - exp(-speed * dt)

        x += (tx - x) * smoothing
        y += (ty - y) * smoothing

        val blinkDuration = if (
            activeEmotion == Emotion.SLEEPY
        ) {
            750f
        } else {
            185f
        }

        val blinkProgress =
            (now - blinkStart) / blinkDuration

        val blink = if (blinkProgress in 0f..1f) {

            sin(blinkProgress * PI).toFloat()

        } else {
            0f
        }

        var left = if (wink == 2) {
            1f
        } else {
            1f - blink
        }

        var right = if (wink == 1) {
            1f
        } else {
            1f - blink
        }

        if (activeEmotion == Emotion.SLEEPY) {

            val sleepy = (
                0.11f + sin(t * 1.2f) * 0.08f
            ).coerceAtLeast(0.025f)

            left *= sleepy
            right *= sleepy
        }

        val divergence = when {

            touching -> 0f

            now < specialUntil && special == 3 ->
                0.95f

            now < specialUntil && special == 4 ->
                -0.95f

            activeEmotion == Emotion.CONFUSED ->
                sin(t * 2.2f) * 0.5f

            else -> 0f
        }

        return EyeFrame(

            emotion = activeEmotion,

            gazeX = x.coerceIn(-1f, 1f),

            gazeY = y.coerceIn(-1f, 1f),

            leftOpen = left.coerceIn(0.025f, 1f),

            rightOpen = right.coerceIn(0.025f, 1f),

            divergence = divergence,

            time = t
        )
    }
}
''')


# ==========================================================
# CANVAS RENDERER
# ==========================================================

write(K + "eyes/EyesRenderer.kt", r'''
package com.eyes.pet.eyes

import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.Path

import com.eyes.pet.animation.EyeFrame
import com.eyes.pet.emotions.Emotion

import kotlin.math.min
import kotlin.math.sin

class EyesRenderer {

    private val paint = Paint(
        Paint.ANTI_ALIAS_FLAG
    )

    private val shape = Path()

    private val pupilColor =
        Color.rgb(46, 46, 50)

    private val tearColor =
        Color.rgb(92, 190, 255)

    fun draw(
        canvas: Canvas,
        size: Float,
        frame: EyeFrame,
        style: EyeStyle
    ) {

        canvas.save()

        canvas.scale(
            size / 1000f,
            size / 1000f
        )

        paint.style = Paint.Style.FILL
        paint.color = style.background

        canvas.drawRect(
            0f, 0f, 1000f, 1000f, paint
        )

        drawEye(
            canvas,
            frame,
            style,
            left = true
        )

        drawEye(
            canvas,
            frame,
            style,
            left = false
        )

        if (frame.emotion == Emotion.CRYING) {

            drawTears(canvas, frame.time, style)
        }

        if (frame.emotion == Emotion.SLEEPY) {

            drawSleep(canvas, frame.time)
        }

        canvas.restore()
    }

    private fun drawEye(
        c: Canvas,
        f: EyeFrame,
        style: EyeStyle,
        left: Boolean
    ) {

        val side = if (left) -1f else 1f

        val centerX =
            500f + side * 222f * style.spacing

        var centerY =
            if (left) 505f else 495f

        var width = if (left) 207f else 210f

        var height = if (left) 304f else 313f

        var rotation =
            side * 3.5f + side * style.tilt

        var pupilMultiplier = 1f

        var upperCut = 0f
        var lowerCut = 0f

        when (f.emotion) {

            Emotion.HAPPY -> {

                height *= 0.89f

                lowerCut = 0.22f

                centerY += sin(f.time * 5f) * 7f
            }

            Emotion.SAD -> {

                height *= 0.83f

                centerY += 42f

                rotation -= side * 11f

                upperCut = 0.15f
            }

            Emotion.SLEEPY -> {
                centerY += 35f
            }

            Emotion.ANGRY -> {

                height *= 0.75f

                rotation -= side * 18f

                upperCut = 0.38f

                pupilMultiplier = 0.9f
            }

            Emotion.CURIOUS -> {

                if (left) {
                    height *= 0.97f
                } else {
                    height *= 1.02f
                }
            }

            Emotion.SCARED -> {

                height *= 1.09f

                pupilMultiplier = 0.55f

                centerY += sin(f.time * 36f) * 6f
            }

            Emotion.EXCITED -> {

                height *= 0.97f

                lowerCut = 0.16f

                centerY += sin(f.time * 8f) * 24f

                pupilMultiplier =
                    1f + sin(f.time * 6f) * 0.08f
            }

            Emotion.BORED -> {

                height *= 0.7f

                upperCut = 0.3f
            }

            Emotion.CRYING -> {

                height *= 0.78f

                rotation -= side * 14f

                centerY += 25f

                upperCut = 0.16f
            }

            Emotion.SURPRISED -> {

                height *= 1.1f

                pupilMultiplier = 0.64f
            }

            Emotion.SHY -> {

                height *= 0.79f

                centerY += 35f

                lowerCut = 0.16f
            }

            Emotion.CONFUSED -> {

                if (left) {
                    height *= 0.7f
                    centerY += 22f
                } else {
                    height *= 1.06f
                    centerY -= 22f
                }

                rotation +=
                    sin(f.time * 2f) * 7f
            }
        }

        width *= style.eyeScale
        height *= style.eyeScale

        width = min(
            width,
            min(centerX, 1000f - centerX) - 15f
        )

        width = min(
            width,
            218f * style.spacing
        )

        val open = if (left) {

            f.leftOpen

        } else {

            f.rightOpen
        }

        val h = height * open

        c.save()

        c.translate(centerX, centerY)

        c.rotate(rotation)

        if (open < 0.075f) {

            paint.color = Color.WHITE
            paint.style = Paint.Style.STROKE
            paint.strokeWidth = 17f
            paint.strokeCap = Paint.Cap.ROUND

            shape.reset()

            shape.moveTo(-width * 0.88f, 0f)

            shape.quadTo(
                0f,
                55f,
                width * 0.88f,
                0f
            )

            c.drawPath(shape, paint)

            paint.style = Paint.Style.FILL

            c.restore()

            return
        }

        shape.reset()

        shape.moveTo(
            -width,
            0f
        )

        shape.cubicTo(

            -width * 1.02f,
            -h * 0.65f,

            -width * 0.62f,
            -h * 1.02f,

            0f,
            -h
        )

        shape.cubicTo(

            width * 0.65f,
            -h * 1.02f,

            width,
            -h * 0.61f,

            width,
            0f
        )

        shape.cubicTo(

            width,
            h * 0.66f,

            width * 0.58f,
            h,

            0f,
            h
        )

        shape.cubicTo(

            -width * 0.63f,
            h * 1.02f,

            -width,
            h * 0.63f,

            -width,
            0f
        )

        shape.close()

        c.clipPath(shape)

        c.clipRect(

            -width - 3f,

            -h + h * upperCut,

            width + 3f,

            h - h * lowerCut
        )

        paint.style = Paint.Style.FILL
        paint.color = Color.WHITE

        c.drawPath(shape, paint)

        val pupilWidth =
            width * 0.55f *
                style.pupilScale *
                pupilMultiplier

        val pupilHeight =
            height * 0.55f *
                style.pupilScale *
                pupilMultiplier

        val moveX = (

            f.gazeX + side * f.divergence

        ).coerceIn(-1f, 1f)

        val pupilX = (

            moveX * width * 0.38f -

                side * width * 0.09f
        )

        val pupilY =
            f.gazeY * height * 0.35f

        paint.color = pupilColor

        c.drawOval(

            pupilX - pupilWidth,

            pupilY - pupilHeight,

            pupilX + pupilWidth,

            pupilY + pupilHeight,

            paint
        )

        c.restore()
    }

    private fun drawTears(
        c: Canvas,
        time: Float,
        style: EyeStyle
    ) {

        paint.style = Paint.Style.FILL

        for (i in 0..5) {

            val side =
                if (i % 2 == 0) -1f else 1f

            val progress =
                (time * 0.85f + i * 0.183f) % 1f

            val x =
                500f +
                    side * 270f * style.spacing +
                    sin(time * 4f + i) * 9f

            val y =
                660f + progress * 310f

            val radius =
                13f + progress * 7f

            paint.color = tearColor

            paint.alpha =
                ((1f - progress) * 255f).toInt()

            c.drawOval(

                x - radius,

                y - radius * 1.7f,

                x + radius,

                y + radius * 1.7f,

                paint
            )
        }

        paint.alpha = 255
    }

    private fun drawSleep(
        c: Canvas,
        time: Float
    ) {

        paint.color = Color.WHITE

        for (i in 0..2) {

            paint.textSize = 43f + i * 16f

            paint.alpha = 100 + i * 50

            c.drawText(

                "Z",

                640f + i * 65f,

                300f - i * 68f +
                    sin(time * 2f + i) * 12f,

                paint
            )
        }

        paint.alpha = 255
    }
}
''')


# ==========================================================
# LIVE COMPOSE CANVAS
# ==========================================================

write(K + "ui/LiveEyes.kt", r'''
package com.eyes.pet.ui

import android.os.SystemClock

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.gestures.detectDragGestures
import androidx.compose.foundation.gestures.detectTapGestures

import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxWidth

import androidx.compose.runtime.*

import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.nativeCanvas
import androidx.compose.ui.input.pointer.pointerInput

import com.eyes.pet.animation.EyesEngine

import com.eyes.pet.emotions.Emotion

import com.eyes.pet.eyes.EyeStyle
import com.eyes.pet.eyes.EyesRenderer

import kotlinx.coroutines.isActive

@Composable
fun LiveEyes(

    style: EyeStyle,

    emotion: Emotion,

    onLongPress: () -> Unit

) {

    val renderer = remember {
        EyesRenderer()
    }

    val engine = remember {
        EyesEngine()
    }

    val start = remember {
        SystemClock.uptimeMillis()
    }

    val longPressAction by rememberUpdatedState(
        onLongPress
    )

    fun elapsed(): Long {
        return SystemClock.uptimeMillis() - start
    }

    var frame by remember {
        mutableStateOf(engine.frame(0L))
    }

    SideEffect {
        engine.emotion = emotion
    }

    LaunchedEffect(engine) {

        while (isActive) {

            withFrameNanos {

                frame = engine.frame(
                    elapsed()
                )
            }
        }
    }

    Canvas(

        modifier = Modifier

            .fillMaxWidth()

            .aspectRatio(1f)

            .pointerInput(Unit) {

                detectTapGestures(

                    onTap = { point ->

                        engine.touch(

                            point.x / size.width * 2f - 1f,

                            point.y / size.height * 2f - 1f,

                            elapsed()
                        )
                    },

                    onLongPress = {
                        longPressAction()
                    }
                )
            }

            .pointerInput(Unit) {

                detectDragGestures {

                    change, _ ->

                    change.consume()

                    engine.touch(

                        change.position.x /
                            size.width * 2f - 1f,

                        change.position.y /
                            size.height * 2f - 1f,

                        elapsed()
                    )
                }
            }

    ) {

        renderer.draw(

            drawContext.canvas.nativeCanvas,

            size.minDimension,

            frame,

            style
        )
    }
}
''')


# ==========================================================
# WIDGET
# ==========================================================

write(K + "widget/EyesWidget.kt", r'''
package com.eyes.pet.widget

import android.app.PendingIntent

import android.appwidget.AppWidgetManager
import android.appwidget.AppWidgetProvider

import android.content.ComponentName
import android.content.Context
import android.content.Intent

import android.graphics.Bitmap
import android.graphics.Canvas

import android.os.Bundle

import android.widget.RemoteViews

import com.eyes.pet.MainActivity
import com.eyes.pet.R

import com.eyes.pet.animation.EyeFrame

import com.eyes.pet.emotions.Emotion

import com.eyes.pet.eyes.EyesRenderer

import com.eyes.pet.storage.EyesStorage

import java.util.Calendar

import kotlin.random.Random

class EyesWidget : AppWidgetProvider() {

    override fun onUpdate(

        context: Context,

        manager: AppWidgetManager,

        ids: IntArray

    ) {

        update(context, manager, ids)
    }

    override fun onAppWidgetOptionsChanged(

        context: Context,

        manager: AppWidgetManager,

        appWidgetId: Int,

        newOptions: Bundle

    ) {

        update(

            context,

            manager,

            intArrayOf(appWidgetId)
        )
    }

    companion object {

        fun refresh(context: Context) {

            val manager =
                AppWidgetManager.getInstance(context)

            val component = ComponentName(

                context,

                EyesWidget::class.java
            )

            update(

                context,

                manager,

                manager.getAppWidgetIds(component)
            )
        }

        private fun update(

            context: Context,

            manager: AppWidgetManager,

            ids: IntArray

        ) {

            if (ids.isEmpty()) {
                return
            }

            val style = EyesStorage(context).load()

            val hour = Calendar.getInstance()
                .get(Calendar.HOUR_OF_DAY)

            val night = hour >= 23 || hour < 7

            val emotion = if (night) {

                Emotion.SLEEPY

            } else {

                listOf(

                    Emotion.CURIOUS,

                    Emotion.HAPPY,

                    Emotion.CURIOUS,

                    Emotion.SURPRISED

                ).random()
            }

            val frame = EyeFrame(

                emotion = emotion,

                gazeX = Random.nextFloat() * 1.4f - 0.7f,

                gazeY = Random.nextFloat() * 0.6f - 0.3f,

                leftOpen = if (night) 0.05f else 1f,

                rightOpen = if (night) 0.05f else 1f
            )

            val bitmap = Bitmap.createBitmap(

                384,

                384,

                Bitmap.Config.ARGB_8888
            )

            EyesRenderer().draw(

                Canvas(bitmap),

                384f,

                frame,

                style
            )

            val intent = Intent(

                context,

                MainActivity::class.java

            ).apply {

                flags = Intent.FLAG_ACTIVITY_CLEAR_TOP or
                    Intent.FLAG_ACTIVITY_SINGLE_TOP
            }

            val pending = PendingIntent.getActivity(

                context,

                100,

                intent,

                PendingIntent.FLAG_IMMUTABLE or
                    PendingIntent.FLAG_UPDATE_CURRENT
            )

            ids.forEach { id ->

                val views = RemoteViews(

                    context.packageName,

                    R.layout.widget_eyes
                )

                views.setImageViewBitmap(

                    R.id.widget_image,

                    bitmap
                )

                views.setOnClickPendingIntent(

                    R.id.widget_root,

                    pending
                )

                manager.updateAppWidget(

                    id,

                    views
                )
            }
        }
    }
}
''')


# ==========================================================
# WIDGET PIN
# ==========================================================

write(K + "widget/WidgetPin.kt", r'''
package com.eyes.pet.widget

import android.appwidget.AppWidgetManager

import android.content.ComponentName
import android.content.Context

import android.widget.Toast

fun requestEyesWidget(context: Context) {

    val manager = AppWidgetManager.getInstance(
        context
    )

    val component = ComponentName(

        context,

        EyesWidget::class.java
    )

    val requested =
        manager.isRequestPinAppWidgetSupported &&
            manager.requestPinAppWidget(

                component,

                null,

                null
            )

    if (!requested) {

        Toast.makeText(

            context,

            "Удерживайте главный экран → Виджеты → EYES",

            Toast.LENGTH_LONG

        ).show()
    }
}
''')


# ==========================================================
# APPEARANCE EDITOR
# ==========================================================

write(K + "ui/AppearanceEditor.kt", r'''
package com.eyes.pet.ui

import androidx.compose.foundation.layout.*

import androidx.compose.material3.*

import androidx.compose.runtime.*

import androidx.compose.ui.Modifier

import androidx.compose.ui.unit.dp

import com.eyes.pet.eyes.EyeStyle

@Composable
fun AppearanceEditor(

    style: EyeStyle,

    onChange: (EyeStyle) -> Unit

) {

    Text(

        "Размер глаз",

        style = MaterialTheme.typography.titleMedium
    )

    Slider(

        value = style.eyeScale,

        onValueChange = {

            onChange(

                style.copy(eyeScale = it)
            )
        },

        valueRange = 0.65f..1.10f
    )

    Text("Размер зрачков")

    Slider(

        value = style.pupilScale,

        onValueChange = {

            onChange(

                style.copy(pupilScale = it)
            )
        },

        valueRange = 0.45f..1.40f
    )

    Text("Расстояние между глазами")

    Slider(

        value = style.spacing,

        onValueChange = {

            onChange(

                style.copy(spacing = it)
            )
        },

        valueRange = 0.78f..1.12f
    )

    Text("Наклон глаз")

    Slider(

        value = style.tilt,

        onValueChange = {

            onChange(

                style.copy(tilt = it)
            )
        },

        valueRange = -15f..15f
    )

    Spacer(Modifier.height(8.dp))

    OutlinedButton(

        onClick = {

            onChange(

                EyeStyle(

                    background = style.background
                )
            )
        }

    ) {

        Text("Сбросить форму глаз")
    }
}
''')


# ==========================================================
# COLOR EDITOR
# ==========================================================

write(K + "ui/BackgroundEditor.kt", r'''
package com.eyes.pet.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable

import androidx.compose.foundation.layout.*

import androidx.compose.foundation.shape.CircleShape

import androidx.compose.material3.*

import androidx.compose.runtime.*

import androidx.compose.runtime.saveable.rememberSaveable

import androidx.compose.ui.Modifier

import androidx.compose.ui.draw.clip

import androidx.compose.ui.graphics.Color

import androidx.compose.ui.unit.dp

@Composable
fun BackgroundEditor(

    selected: Int,

    onColor: (Int) -> Unit

) {

    val colors = listOf(

        0xFF000000.toInt(),

        0xFF303238.toInt(),

        0xFFB82132.toInt(),

        0xFF174BBF.toInt(),

        0xFF702AB9.toInt(),

        0xFF148449.toInt(),

        0xFFCB397D.toInt()
    )

    var hex by rememberSaveable {

        mutableStateOf(

            String.format(

                "%06X",

                selected and 0xFFFFFF
            )
        )
    }

    var error by remember {

        mutableStateOf<String?>(null)
    }

    Text(

        "Цвет фона",

        style = MaterialTheme.typography.titleMedium
    )

    Spacer(Modifier.height(16.dp))

    colors.chunked(4).forEach { row ->

        Row(

            modifier = Modifier.fillMaxWidth(),

            horizontalArrangement =
                Arrangement.spacedBy(12.dp)

        ) {

            row.forEach { color ->

                Box(

                    modifier = Modifier

                        .size(48.dp)

                        .clip(CircleShape)

                        .background(Color(color))

                        .border(

                            if (selected == color) {

                                3.dp

                            } else {

                                1.dp
                            },

                            if (selected == color) {

                                Color.White

                            } else {

                                Color.DarkGray
                            },

                            CircleShape
                        )

                        .clickable {

                            hex = String.format(

                                "%06X",

                                color and 0xFFFFFF
                            )

                            error = null

                            onColor(color)
                        }
                )
            }
        }

        Spacer(Modifier.height(12.dp))
    }

    OutlinedTextField(

        value = hex,

        onValueChange = {

            hex = it.removePrefix("#").take(6)

            error = null
        },

        label = {

            Text("HEX-цвет")
        },

        singleLine = true,

        isError = error != null,

        modifier = Modifier.fillMaxWidth()
    )

    if (error != null) {

        Text(

            error.orEmpty(),

            color = MaterialTheme.colorScheme.error
        )
    }

    Spacer(Modifier.height(12.dp))

    Button(

        onClick = {

            when {

                !hex.matches(

                    Regex("[0-9a-fA-F]{6}")

                ) -> {

                    error = "Введите 6 символов HEX"
                }

                hex.equals(

                    "FFFFFF",

                    ignoreCase = true

                ) -> {

                    error = "Белый фон запрещён"
                }

                else -> {

                    val color = android.graphics.Color
                        .parseColor("#$hex")

                    error = null

                    onColor(color)
                }
            }
        }

    ) {

        Text("Применить цвет")
    }
}
''')


# ==========================================================
# EMOTION GALLERY
# ==========================================================

write(K + "ui/EmotionGallery.kt", r'''
package com.eyes.pet.ui

import androidx.compose.foundation.layout.*

import androidx.compose.material3.*

import androidx.compose.runtime.Composable

import androidx.compose.ui.Modifier

import androidx.compose.ui.unit.dp

import com.eyes.pet.emotions.Emotion

@Composable
fun EmotionGallery(

    selected: Emotion,

    onSelect: (Emotion) -> Unit

) {

    Text(

        "Выражения глаз",

        style = MaterialTheme.typography.titleMedium
    )

    Spacer(Modifier.height(12.dp))

    Emotion.entries.chunked(2).forEach { row ->

        Row(

            modifier = Modifier.fillMaxWidth(),

            horizontalArrangement =
                Arrangement.spacedBy(8.dp)

        ) {

            row.forEach { emotion ->

                FilterChip(

                    selected = selected == emotion,

                    onClick = {

                        onSelect(emotion)
                    },

                    label = {

                        Text(emotion.title)
                    },

                    modifier = Modifier.weight(1f)
                )
            }
        }
    }
}
''')


# ==========================================================
# MAIN ACTIVITY
# ==========================================================

write(K + "MainActivity.kt", r'''
package com.eyes.pet

import android.os.Bundle

import androidx.activity.ComponentActivity

import androidx.activity.compose.BackHandler
import androidx.activity.compose.setContent

import androidx.activity.enableEdgeToEdge

import androidx.compose.foundation.layout.*

import androidx.compose.foundation.rememberScrollState

import androidx.compose.foundation.verticalScroll

import androidx.compose.foundation.shape.RoundedCornerShape

import androidx.compose.material3.*

import androidx.compose.runtime.*

import androidx.compose.runtime.saveable.rememberSaveable

import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier

import androidx.compose.ui.draw.clip

import androidx.compose.ui.graphics.Color

import androidx.compose.ui.platform.LocalContext

import androidx.compose.ui.text.font.FontWeight

import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

import com.eyes.pet.emotions.Emotion

import com.eyes.pet.eyes.EyeStyle

import com.eyes.pet.storage.EyesStorage

import com.eyes.pet.ui.*

import com.eyes.pet.widget.EyesWidget

import com.eyes.pet.widget.requestEyesWidget

import kotlinx.coroutines.delay

class MainActivity : ComponentActivity() {

    override fun onCreate(
        savedInstanceState: Bundle?
    ) {

        super.onCreate(savedInstanceState)

        enableEdgeToEdge()

        setContent {

            MaterialTheme(

                colorScheme = darkColorScheme(

                    primary = Color(0xFFDDE5FF),

                    onPrimary = Color(0xFF10131C),

                    background = Color(0xFF08090B),

                    surface = Color(0xFF15171C),

                    onSurface = Color.White
                )

            ) {

                Surface(

                    modifier = Modifier.fillMaxSize(),

                    color =
                        MaterialTheme.colorScheme.background

                ) {

                    EyesHome()
                }
            }
        }
    }

    override fun onStop() {

        super.onStop()

        EyesWidget.refresh(applicationContext)
    }
}

@Composable
private fun EyesHome() {

    val context = LocalContext.current

    val storage = remember(context) {

        EyesStorage(context)
    }

    var style by remember {

        mutableStateOf(storage.load())
    }

    var page by rememberSaveable {

        mutableStateOf("home")
    }

    var emotionName by rememberSaveable {

        mutableStateOf(Emotion.CURIOUS.name)
    }

    val emotion = Emotion.valueOf(emotionName)

    val scroll = rememberScrollState()

    fun updateStyle(newStyle: EyeStyle) {

        style = newStyle

        storage.save(newStyle)
    }

    LaunchedEffect(style) {

        delay(450L)

        EyesWidget.refresh(context)
    }

    LaunchedEffect(page) {

        scroll.scrollTo(0)
    }

    BackHandler(enabled = page != "home") {

        page = "home"
    }

    Column(

        modifier = Modifier

            .fillMaxSize()

            .safeDrawingPadding()

            .padding(horizontal = 20.dp)

            .verticalScroll(scroll),

        horizontalAlignment =
            Alignment.CenterHorizontally

    ) {

        Spacer(Modifier.height(22.dp))

        Text(

            "EYES",

            fontWeight = FontWeight.Bold,

            fontSize = 30.sp,

            letterSpacing = 7.sp
        )

        Spacer(Modifier.height(6.dp))

        Text(

            emotion.title,

            color = Color(0xFF9EA2AD),

            fontSize = 14.sp
        )

        Spacer(Modifier.height(20.dp))

        Box(

            modifier = Modifier

                .widthIn(max = 390.dp)

                .fillMaxWidth()

                .clip(RoundedCornerShape(32.dp))

        ) {

            LiveEyes(

                style = style,

                emotion = emotion,

                onLongPress = {

                    page = "emotions"
                }
            )
        }

        Spacer(Modifier.height(12.dp))

        Text(

            "Проведи пальцем, чтобы поиграть",

            color = Color(0xFF9296A1),

            fontSize = 13.sp
        )

        Spacer(Modifier.height(22.dp))

        if (page == "home") {

            EyesButton("Настроить глаза") {

                page = "appearance"
            }

            EyesButton("Фон") {

                page = "background"
            }

            EyesButton("Эмоции") {

                page = "emotions"
            }

            Spacer(Modifier.height(8.dp))

            Button(

                onClick = {

                    requestEyesWidget(context)
                },

                modifier = Modifier

                    .fillMaxWidth()

                    .height(56.dp),

                shape = RoundedCornerShape(18.dp)

            ) {

                Text(

                    "Добавить виджет",

                    fontSize = 16.sp
                )
            }

        } else {

            Card(

                modifier = Modifier.fillMaxWidth(),

                shape = RoundedCornerShape(22.dp),

                colors = CardDefaults.cardColors(

                    containerColor = Color(0xFF15171C)
                )

            ) {

                Column(

                    modifier = Modifier.padding(18.dp)

                ) {

                    when (page) {

                        "appearance" -> {

                            AppearanceEditor(

                                style = style,

                                onChange = {

                                    updateStyle(it)
                                }
                            )
                        }

                        "background" -> {

                            BackgroundEditor(

                                selected = style.background,

                                onColor = {

                                    updateStyle(

                                        style.copy(

                                            background = it
                                        )
                                    )
                                }
                            )
                        }

                        "emotions" -> {

                            EmotionGallery(

                                selected = emotion,

                                onSelect = {

                                    emotionName = it.name
                                }
                            )
                        }
                    }
                }
            }

            Spacer(Modifier.height(12.dp))

            EyesButton("Назад") {

                page = "home"
            }
        }

        Spacer(Modifier.height(24.dp))

        Text(

            "EYES  •  0.1",

            color = Color(0xFF696D76),

            fontSize = 12.sp
        )

        Spacer(Modifier.height(30.dp))
    }
}

@Composable
private fun EyesButton(

    title: String,

    action: () -> Unit

) {

    FilledTonalButton(

        onClick = action,

        modifier = Modifier

            .fillMaxWidth()

            .height(54.dp),

        shape = RoundedCornerShape(17.dp),

        colors = ButtonDefaults.filledTonalButtonColors(

            containerColor = Color(0xFF191C22),

            contentColor = Color.White
        )

    ) {

        Text(

            title,

            fontSize = 16.sp
        )
    }

    Spacer(Modifier.height(10.dp))
}
''')


print("")
print("========================================")
print(" EYES ANDROID PROJECT GENERATED")
print("========================================")
print("")

files = list(Path("app").rglob("*"))

for item in files:
    if item.is_file():
        print(item)

print("")
print("Project generation completed.")
