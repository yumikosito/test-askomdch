from playwright.sync_api import sync_playwright
import os
from datetime import datetime

# Create base directories for videos
os.makedirs("videos/failures", exist_ok=True)
os.makedirs("videos/all", exist_ok=True)


def before_all(context):
    """Initialize Playwright before all tests"""
    context.playwright = sync_playwright().start()
    # Create a persistent browser instance
    context.browser = context.playwright.chromium.launch(
        headless=False,
        args=['--start-maximized']
    )

def before_scenario(context, scenario):
    """Create a new page for each scenario and start video recording"""
    try:
        # Clean up scenario and feature names for file naming
        feature_name = scenario.feature.name.lower().replace(' & ', '_and_')
        scenario_name = scenario.name.lower()
        
        # Remove special characters and spaces
        for char in ['&', '@', ':', ',', '.', '"', "'", '(', ')', '[', ']', '{', '}', '!', '?', '/', '\\']:
            feature_name = feature_name.replace(char, '')
            scenario_name = scenario_name.replace(char, '')
        
        # Replace multiple spaces with single underscore
        feature_name = '_'.join(feature_name.split())
        scenario_name = '_'.join(scenario_name.split())
        
        # Generate video file name with feature and scenario names
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        video_name = f"{feature_name}_{scenario_name}_{timestamp}.webm"
        context.video_name = video_name
        
        # Create new page with video recording
        context.page = context.browser.new_page(
            viewport={'width': 1280, 'height': 720},
            record_video_dir="videos/all",
            record_video_size={'width': 1280, 'height': 720}
        )
        
        # Store video path for later use
        video = context.page.video
        if video:
            context.video_path = f"videos/all/{video_name}"
        timeout = int(context.config.userdata.get("timeout", 30000))
        context.page.set_default_timeout(timeout)
        
        # Add error handling
        context.page.on("pageerror", lambda err: print(f"Page error: {err}"))
        context.page.on("console", lambda msg: print(f"Browser console: {msg.text}"))
    except Exception as e:
        print(f"Error during setup: {e}")
        raise


def after_scenario(context, scenario):
    """Clean up after each scenario and save video"""
    try:
        if hasattr(context, "page"):
            try:
                # Wait for any pending network requests to complete
                context.page.wait_for_load_state("networkidle")
                
                # Add delay to ensure last step and any animations are captured
                context.page.wait_for_timeout(2000)  # 2 second delay
                
                # Save video with proper name
                video = context.page.video
                if video:
                    # Close page which stops video recording
                    context.page.close()
                    # Wait for video to be saved
                    video.save_as(context.video_path)
                    
                    # For failed scenarios, copy video to failures directory
                    if scenario.status == "failed":
                        failure_path = f"videos/failures/FAILED_{context.video_name}"
                        os.system(f'cp "{context.video_path}" "{failure_path}"')
                else:
                    # If no video, just close the page
                    context.page.close()
                    
            except Exception as e:
                print(f"Error during page cleanup: {e}")
    except Exception as e:
        print(f"Error during cleanup: {e}")

def after_all(context):
    """Clean up Playwright after all tests"""
    try:
        if hasattr(context, "browser"):
            context.browser.close()
        if hasattr(context, "playwright"):
            context.playwright.stop()
    except Exception as e:
        print(f"Error during final cleanup: {e}")
