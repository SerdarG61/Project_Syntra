
class PredictionsDetailsController:
    def __init__(self, modeldata, modeldatabase, view3b):
        self.modeldata = modeldata
        self.modeldatabase = modeldatabase
        self.view3b = view3b

        self.predictionslist = self.modeldata.predictions_list
        self.range = len(self.modeldata.predictions_list) - 1

        self.index = 0

        if self.predictionslist:
            #Show the first prediction of the list when program starts
            self.show_prediction_details(self.predictionslist[self.index])

        #Connect to the back and next buttons
        self.view3b.back_btn.clicked.connect(self.handle_backbutton)
        self.view3b.next_btn.clicked.connect(self.handle_nextbutton)



    def handle_backbutton(self):
        if self.index > 0:
            self.index -= 1
            self.show_prediction_details(self.predictionslist[self.index])


    def handle_nextbutton(self):
        if self.index < self.range:
            self.index += 1
            self.show_prediction_details(self.predictionslist[self.index])


    def show_prediction_details(self, data):

        # Set each detail in the right Entry
        self.view3b.accountname_input.setText(data[2])
        self.view3b.title_input.setText(data[1])
        self.view3b.symbol_input.setText(data[10])
        self.view3b.timeframe_custom_input.setText(data[11])
        self.view3b.postdate_input.setText(data[3])
        self.view3b.price_input.setText(str(data[5]))
        self.view3b.tp_input.setText(str(data[6]))
        self.view3b.sl_input.setText(str(data[7]))
        self.view3b.profit_input.setText(str(data[8]))
        self.view3b.loss_input.setText(str(data[9]))
        self.view3b.indicator_input.setText(data[12])
        self.view3b.update_image_label(data[15])