import pyautogui
import pygetwindow as gw
import time
import sys

class Device:
    
    def __init__(self,window_title):

        self.window_title=window_title
        self.CONFIDENCE = 0.85
        self.MOVE_DURATION = 0.3
        self.CLICK_DELAY = 5

        pyautogui.FAILSAFE = True


        self.path_measurement=r"C:\TUC\03 Scripts\Laborinstrumente\src\TOCS\icons\measurement.png"
        self.path_save=r"C:\TUC\03 Scripts\Laborinstrumente\src\TOCS\icons\save.png"
        self.path_saveBottom=r"C:\TUC\03 Scripts\Laborinstrumente\src\TOCS\icons\saveBottom.png"
        self.path_export=r"C:\TUC\03 Scripts\Laborinstrumente\src\TOCS\icons\export.png"
        self.path_msadd=r"C:\TUC\03 Scripts\Laborinstrumente\src\TOCS\icons\msadd.png"
        self.path_mnew=r"C:\TUC\03 Scripts\Laborinstrumente\src\TOCS\icons\mnew.png"
        self.path_closeothers=r"C:\TUC\03 Scripts\Laborinstrumente\src\TOCS\icons\closeothers.png"
        self.path_tocs=r"C:\TUC\03 Scripts\Laborinstrumente\src\TOCS\icons\tocs.png"
        self.path_error=r"C:\TUC\03 Scripts\Laborinstrumente\src\TOCS\icons\error.png"

    def activate_window(self):
        """
        Find and activate target window.
        """

        windows = gw.getWindowsWithTitle(self.window_title)

        if not windows:
            raise Exception(f"Window not found: {self.window_title}")

        win = windows[0]

        if win.isMinimized:
            win.restore()

        win.activate()

        time.sleep(1)

        print(f"Activated window: {win.title}")

        return win


    def find_and_click(self,image_path,
                    timeout=15):
        """
        Search for image on screen and click it.
        """

        print(f"Searching for: {image_path}")

        start_time = time.time()

        while True:

            location = pyautogui.locateCenterOnScreen(
                image_path,
                confidence=self.CONFIDENCE
            )

            if location is not None:

                x, y = location

                print(f"Found {image_path} at ({x}, {y})")

                pyautogui.moveTo(
                    x,
                    y,
                    duration=self.MOVE_DURATION
                )

                pyautogui.click()

                time.sleep(self.CLICK_DELAY)

                return True

            if time.time() - start_time > timeout:
                raise Exception(f"Timeout finding image: {image_path}")

            time.sleep(0.5)


    def find_and_rightclick(self,image_path,
                    timeout=15):
        """
        Search for image on screen and click it.
        """

        print(f"Searching for: {image_path}")

        start_time = time.time()

        while True:

            location = pyautogui.locateCenterOnScreen(
                image_path,
                confidence=self.CONFIDENCE
            )

            if location is not None:

                x, y = location

                print(f"Found {image_path} at ({x}, {y})")

                pyautogui.moveTo(
                    x,
                    y,
                    duration=self.MOVE_DURATION
                )

                pyautogui.click(button='right')

                time.sleep(self.CLICK_DELAY)

                return True

            if time.time() - start_time > timeout:
                raise Exception(f"Timeout finding image: {image_path}")

            time.sleep(0.5)

    def older_run_measurement(self,TOCS_time):
        ## Replaced on 09.07
        try:

            # Activate remote software window
            self.activate_window()

            time.sleep(2)

            self.find_and_click(self.path_measurement)

            time.sleep(TOCS_time)

            self.find_and_click(self.path_save)
            time.sleep(2)
            
            #self.find_and_click(self.path_saveBottom)
            pyautogui.press('enter')
            time.sleep(2)
            
            self.find_and_click(self.path_export)
            time.sleep(2)

            #self.find_and_click(self.path_saveBottom)
            pyautogui.press('enter')
            time.sleep(2)

            self.find_and_click(self.path_msadd)
            time.sleep(2)

            self.find_and_rightclick(self.path_mnew)
            time.sleep(2)

            self.find_and_click(self.path_closeothers)
            time.sleep(2)

        except Exception as e:

            print(f"\nERROR: {e}")
            sys.exit(1)

    def old_run_measurement(self,TOCS_time):
        
        try:

            # Activate remote software window
            self.activate_window()
            time.sleep(2)

            self.find_and_click(self.path_tocs)
            time.sleep(10)

            pyautogui.hotkey('ctrl', 'o')
            time.sleep(2)

            pyautogui.press('enter')
            time.sleep(2)

            self.find_and_click(self.path_msadd)
            time.sleep(2)

            #self.find_and_rightclick(self.path_mnew)
            #time.sleep(2)

            #self.find_and_click(self.path_closeothers)
            #time.sleep(2)

            self.find_and_click(self.path_measurement)
            time.sleep(TOCS_time)

            self.find_and_click(self.path_save)
            time.sleep(2)
            
            #self.find_and_click(self.path_saveBottom)
            pyautogui.press('enter')
            time.sleep(2)
            
            self.find_and_click(self.path_export)
            time.sleep(2)

            #self.find_and_click(self.path_saveBottom)
            pyautogui.press('enter')
            time.sleep(2)

            #self.find_and_click(self.path_msadd)
            #time.sleep(2)

            pyautogui.hotkey('ctrl', 'q')
            time.sleep(2)

        except Exception as e:

            print(f"\nERROR: {e}")
            sys.exit(1)


    
    def run_measurement(self,TOCS_time):

        # error check implemented for 3OPMEFR402 on 03.08

        try:

            # Activate remote software window
            self.activate_window()
            time.sleep(2)

            self.find_and_click(self.path_tocs)
            time.sleep(10)

            pyautogui.hotkey('ctrl', 'o')
            time.sleep(2)

            pyautogui.press('enter')
            time.sleep(2)

            self.find_and_click(self.path_msadd)
            time.sleep(60) # change from 2 to 60s on 22.12.26 as hold time while the sensor warming up.

            self.find_and_click(self.path_measurement)
            time.sleep(TOCS_time)

            self.check(self.path_error)
            time.sleep(2)

            for i in range(5):

                if self.found:
                    print("Error in the measurement, repeating...")
                    self.new_measurement(TOCS_time)
                    time.sleep(2)

                    self.check(self.path_error)
                    time.sleep(2)

            self.find_and_click(self.path_save)
            time.sleep(2)
            
            pyautogui.press('enter')
            time.sleep(2)
            
            self.find_and_click(self.path_export)
            time.sleep(2)

            pyautogui.press('enter')
            time.sleep(2)

            pyautogui.hotkey('ctrl', 'q')
            time.sleep(2)

        except Exception as e:

            print(f"\nERROR: {e}")
            sys.exit(1)


    def new_measurement(self,TOCS_time):

        self.activate_window()
        time.sleep(2)

        pyautogui.press('enter')
        time.sleep(2)

        pyautogui.hotkey('ctrl', 'q')
        time.sleep(2)

        pyautogui.hotkey('ctrl', 'q')
        time.sleep(2)

        pyautogui.press('enter')
        time.sleep(2)

        self.find_and_click(self.path_tocs)
        time.sleep(20) 

        pyautogui.hotkey('ctrl', 'o')
        time.sleep(2)

        pyautogui.press('enter')
        time.sleep(2)

        self.find_and_click(self.path_msadd)
        time.sleep(2)

        self.find_and_click(self.path_measurement)
        time.sleep(TOCS_time)


    def check(self,image_path):
        """
        Search for image on screen
        """

        print(f"Searching for error: {image_path}")
        pyautogui.useImageNotFoundException(False)

        self.found=False

        found = pyautogui.locateOnScreen(
                image_path,
                confidence=self.CONFIDENCE
            )

        if found:

            print(f"Error found")
            self.found=found

        pyautogui.useImageNotFoundException(True)
                
